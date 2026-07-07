"""
URLs for visualization
"""
from django.urls import path
from . import views

app_name = 'visualization'

urlpatterns = [
    path('line/', views.line_chart, name='line'),
    path('bar/', views.bar_chart, name='bar'),
    path('heatmap/', views.heatmap, name='heatmap'),
    path('time-distribution/', views.time_distribution, name='time-distribution'),
]
