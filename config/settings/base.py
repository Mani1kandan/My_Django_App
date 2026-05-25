# config/settings/base.py
import os
import environ
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent

env = environ.Env()
environ.Env.read_env(
    os.path.join(BASE_DIR, '.env')
)

# # 1. Use env() to get the database URL securely
DATABASES = {
    'default': env.db('DATABASE_URL')
}

# 2. THE INTERVIEW FLEX: Connection Pooling
# By default, Django closes the DB connection after every request. 
# Setting CONN_MAX_AGE keeps the connection alive for 60 seconds, 
# drastically reducing overhead and speeding up your API.
DATABASES['default']['CONN_MAX_AGE'] = 60
MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',  # Fixes E410
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',  # Fixes E408
    'django.contrib.messages.middleware.MessageMiddleware',  # Fixes E409
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates', # Fixes E403
        'DIRS': [], 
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
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # 1. Third-Party Apps
    'rest_framework', 
    
    # 2. Your Local Apps
    'users',    # Must be registered so Django finds your Custom User
    'tickets',  # Must be registered so Django finds your Ticket model
]

AUTH_USER_MODEL='users.User'

DEBUG=True
ALLOWED_HOSTS=['localhost','127.0.0.1']

STATIC_URL='/static/'

ROOT_URLCONF='config.urls'

SECRET_KEY=env('DJANGO_SECRET_KEY',default='fallback-secret-key-for-dev')

REST_FRAMEWORK={
    'DEFAULT_AUTHENTICATION_CLASSES':[
        'rest_framework_simplejwt.authentication.JWTAuthentication',
        'rest_framework.authentication.SessionAuthentication'
    ]
}