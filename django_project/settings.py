"""
Django settings for django_assignment project.
"""

SECRET_KEY = 'django-insecure-trainee-assignment-key-2024'

DEBUG = True

ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.contenttypes',
    'django.contrib.auth',
    'signals_demo',  # Our custom app for signal demonstrations
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': 'db.sqlite3',
    }
}

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Required for Django setup
ROOT_URLCONF = 'django_project.urls'
