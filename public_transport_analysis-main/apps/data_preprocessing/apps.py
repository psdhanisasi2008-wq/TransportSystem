"""
Apps configuration
"""
from django.apps import AppConfig


class DataPreprocessingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.data_preprocessing'
