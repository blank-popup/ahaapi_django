"""Database application configuration."""

from django.apps import AppConfig
from django.db.models.signals import class_prepared

from ahaapi.util.db.naming import add_table_prefix


def apply_table_prefix(sender, **kwargs):
    """Apply the project prefix to managed database tables."""

    opts = sender._meta

    if opts.abstract or opts.proxy or not opts.managed:
        return

    opts.db_table = add_table_prefix(opts.db_table)


class DatabaseConfig(AppConfig):
    """Configure database naming conventions."""

    default_auto_field = "django.db.models.BigAutoField"
    name = "ahaapi.util"
    verbose_name = "Database Utilities"

    def __init__(self, app_name, app_module):
        super().__init__(app_name, app_module)

        class_prepared.connect(
            apply_table_prefix,
            dispatch_uid="aha_apply_table_prefix",
            weak=False,
        )
