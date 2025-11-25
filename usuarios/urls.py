# usuarios/urls.py

from django.urls import path
from . import views


app_name = 'usuarios' 

urlpatterns = [
    # Autenticación (Nombres usados en el Front-end: login, register, logout)
    path('login/', views.login_view, name='login'), # Suponiendo que la vista se llama 'login_view'
    path('register/', views.register, name='register'),
    path('logout/', views.logout_view, name='logout'),
    
    # Home Page (La Landing Page)
    path('home/', views.home, name='home'),
    path('', views.login_view, name='root'), # Ruta por defecto si el servidor apunta a /usuarios/

    # CRUD de Administrador (De acuerdo al código que me enviaste)
    path('panel/', views.panel_admin, name='panel_admin'),
    path('panel/usuarios/', views.usuarios_list, name='usuarios_list'),
    # ... CRUDs de usuarios, reservas, canchas admin...
]