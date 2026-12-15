from django.apps import AppConfig


class AuthenticationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ahaapi.api.system.authentication"
    label = "authentication"
    verbose_name = "Authentication"
