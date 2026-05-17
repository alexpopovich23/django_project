INSTALLED_APPS += ['django_filters']

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'djangodb',
        'USER': 'postgresql',
        'PASSWORD': 'justsk1488',
        'HOST': '127.0.0.1',
        'PORT': '5432',
    }
}
