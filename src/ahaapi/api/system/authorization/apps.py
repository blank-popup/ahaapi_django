from django.apps import AppConfig


class AuthorizationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "ahaapi.api.system.authorization"
    label = "authorization"
    verbose_name = "Authorization"
