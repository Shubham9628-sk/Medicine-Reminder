from django.apps import AppConfig


class MedicineConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reminder_app'

    def ready(self):

        from .scheduler import start

        start()