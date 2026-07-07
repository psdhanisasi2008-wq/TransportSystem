"""
URLs for data preprocessing
"""
from django.urls import path
from . import views

app_name = 'data_preprocessing'

urlpatterns = [
    path('records/', views.get_records, name='records'),
    path('quality/', views.get_data_quality, name='quality'),
    path('logs/', views.get_processing_logs, name='logs'),
]
