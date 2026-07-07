"""
URLs for anomaly detection
"""
from django.urls import path
from . import views

app_name = 'anomaly_detection'

urlpatterns = [
    path('detect/', views.detect, name='detect'),
    path('active/', views.active_anomalies, name='active'),
    path('statistics/', views.statistics, name='statistics'),
    path('<str:anomaly_id>/update/', views.update_status, name='update'),
]
