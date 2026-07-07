"""
URLs for data collection app
"""
from django.urls import path
from . import views

app_name = 'data_collection'

urlpatterns = [
    path('upload/', views.upload_csv, name='upload'),
    path('history/', views.get_upload_history, name='history'),
]
