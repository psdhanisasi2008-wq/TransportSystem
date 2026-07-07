"""
Main URL configuration for transport analytics system.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from apps.dashboard.views import index, signup

urlpatterns = [
    path('', index, name='index'),
    path('admin/', admin.site.urls),
    path('', include('django.contrib.auth.urls')),
    path('signup/', signup, name='signup'),
    path('dashboard/', include('apps.dashboard.urls')),
    path('api/', include('apps.api.urls')),
    path('api/data/', include('apps.data_collection.urls')),
    path('api/analysis/', include('apps.data_analysis.urls')),
    path('api/charts/', include('apps.visualization.urls')),
    path('api/simulation/', include('apps.simulation.urls')),
    path('api/anomalies/', include('apps.anomaly_detection.urls')),
    path('api/chat/', include('apps.chatbot.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
