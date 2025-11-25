"""
URL configuration for reservas_canchas project.
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),

    # 🚨 INCLUSIÓN DE USUARIOS (Con Namespace para Home/Login/Logout) 🚨
    # Esto rompe el ciclo infinito
    path('', include(('usuarios.urls', 'usuarios'), namespace='usuarios')), 

    # INCLUSIÓN DE CANCHAS
    path('canchas/', include(('canchas.urls', 'canchas'), namespace='canchas')),

    # INCLUSIÓN DE RESERVAS
    path('reservas/', include(('reservas.urls', 'reservas'), namespace='reservas')),
]

# CONFIGURACIÓN DE ARCHIVOS MEDIA Y STATIC (MODO DEBUG)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)