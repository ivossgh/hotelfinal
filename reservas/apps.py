from django.apps import AppConfig


class ReservasConfig(AppConfig):
    name = 'reservas'

class ReservasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'reservas'

    def ready(self):
        import reservas.signals  # Importa os sinais para garantir que sejam registrados