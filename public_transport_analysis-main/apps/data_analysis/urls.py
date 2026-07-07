"""
URLs for data analysis
"""
from django.urls import path
from . import views

app_name = 'data_analysis'

urlpatterns = [
    path('peak-hours/', views.peak_hours, name='peak-hours'),
    path('route/', views.route_analysis, name='route'),
    path('trends/', views.trends, name='trends'),
    path('busiest-routes/', views.busiest_routes, name='busiest-routes'),
    path('hourly-stats/', views.hourly_stats, name='hourly-stats'),
]
