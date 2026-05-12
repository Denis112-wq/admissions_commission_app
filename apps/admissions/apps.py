from django.apps import AppConfig


class AdmissionsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.admissions'
    verbose_name = 'Приемная комиссия'

    def ready(self):
        from . import signals  # noqa: F401
