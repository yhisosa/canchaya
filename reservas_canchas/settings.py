"""
Django settings for reservas_canchas project.
"""

from pathlib import Path

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent
TEMPLATES_DIRS = BASE_DIR / 'templates'


# Quick-start development settings - unsuitable for production
SECRET_KEY = 'django-insecure-7-b35h%g-bxq23+4cz5rau83&&zs@9t^%a929q36@35y#-60*p'
DEBUG = True
ALLOWED_HOSTS = []


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'usuarios',
    'ubicaciones',
    'recintos',
    'canchas',
    'reservas',
    'pagos',
    'calificaciones',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'reservas_canchas.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [TEMPLATES_DIRS],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'reservas_canchas.wsgi.application'


# Database
# Configuración para MySQL usando XAMPP
import pymysql
pymysql.install_as_MySQLdb()

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'reservas_canchas',  # Nombre de la base de datos creada en phpMyAdmin
        'USER': 'root',              # Usuario de MySQL (default en XAMPP)
        'PASSWORD': '',              # Contraseña (debe estar vacía si XAMPP no tiene)
        'HOST': '127.0.0.1',         # Dirección del servidor
        'PORT': '3306',              # Puerto por defecto
        'OPTIONS': {
            'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}


# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
LANGUAGE_CODE = 'es-cl'
TIME_ZONE = 'America/Santiago'
USE_I18N = True
USE_TZ = True


# Static files (CSS, JavaScript, Images para diseño - Archivos Estáticos)
STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / "static"] # Busca archivos estáticos dentro de la carpeta 'static'


# 🚨 CONFIGURACIÓN ADICIONAL PARA IMÁGENES SUBIDAS (Archivos Media) 🚨
# Esta configuración permite que las imágenes de las canchas funcionen:
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
# -----------------------------------------------------------------


# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
AUTH_USER_MODEL = 'usuarios.Usuario'