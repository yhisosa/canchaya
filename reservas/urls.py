# reservas/urls.py

from django.urls import path
from . import views

# 🚨 LÍNEA CRUCIAL: app_name debe estar definido 🚨
app_name = 'reservas' 

# 🚨 DEFINICIÓN CORRECTA DE LA LISTA DE PATRONES 🚨
urlpatterns = [
    # 1. Rutas del Cliente
    path('crear/<int:cancha_id>/', views.crear_reserva, name='crear_reserva'), 
    path('guardar/', views.guardar_reserva, name='guardar_reserva'),
    path('mis-reservas/', views.listar_reservas, name='listar_reservas'), 
    
    # 2. Rutas de Utilidad/Admin
    path('cancelar/<int:reserva_id>/', views.cancelar_reserva, name='cancelar_reserva'),
    path('pago/<int:reserva_id>/', views.pago_reserva, name='pago_reserva'),
    
    # 3. Vistas de Administración (Usando las vistas de cliente como base)
    path('admin/list/', views.listar_reservas, name='admin_reserva_list'),
    path('admin/modificar/<int:reserva_id>/', views.admin_reserva_edit, name='modificar_reserva'),
    path('api/horas-disponibles/', views.horas_disponibles, name='horas_disponibles'),
]