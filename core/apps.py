from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = 'core'

    def ready(self):
        # Connects the sign-in watch (failed attempts, lockouts) to Django's signals.
        from . import security  # noqa: F401
