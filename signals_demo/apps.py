from django.apps import AppConfig


class SignalsDemoConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'signals_demo'

    def ready(self):
        # Import signals module so all signal handlers are registered
        # when the app starts. This is the standard Django pattern.
        import signals_demo.signals  # noqa: F401
