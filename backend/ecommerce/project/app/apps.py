# from django.apps import AppConfig


# class AppConfig(AppConfig):
#     name = 'app'

# api/apps.py
from django.apps import AppConfig

class ApiConfig(AppConfig):
    # default_auto_field = 'django.db.models.BigAutoField'
    name = 'app'  # <-- This must match the folder name exactly

