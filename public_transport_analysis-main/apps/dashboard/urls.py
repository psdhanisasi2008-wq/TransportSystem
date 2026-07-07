"""
URLs for dashboard
"""
from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('stats/', views.get_dashboard_stats, name='stats'),
    path('routes/', views.get_routes, name='routes'),
    path('cities/', views.get_cities, name='cities'),
    path('dates/', views.get_dates, name='dates'),
]
