"""
URLs for simulation
"""
from django.urls import path
from . import views

app_name = 'simulation'

urlpatterns = [
    path('run/', views.run_simulation, name='run'),
    path('results/', views.get_results, name='results'),
]
