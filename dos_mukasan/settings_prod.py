import os
from .settings import *

DEBUG = False

_secret_key = os.environ.get('DJANGO_SECRET_KEY')
if not _secret_key:
    raise RuntimeError(
        "DJANGO_SECRET_KEY environment variable is not set. "
        "Set it before starting the server in production."
    )
SECRET_KEY = _secret_key

_hosts = os.environ.get('ALLOWED_HOSTS', 'dos-mukasan.kz,www.dos-mukasan.kz')
ALLOWED_HOSTS = [h.strip() for h in _hosts.split(',') if h.strip()]

SECURE_SSL_REDIRECT             = True
SECURE_PROXY_SSL_HEADER         = ('HTTP_X_FORWARDED_PROTO', 'https')

SECURE_HSTS_SECONDS             = 31_536_000
SECURE_HSTS_INCLUDE_SUBDOMAINS  = True
SECURE_HSTS_PRELOAD             = True

SESSION_COOKIE_SECURE           = True
CSRF_COOKIE_SECURE              = True
SESSION_COOKIE_HTTPONLY         = True
CSRF_COOKIE_HTTPONLY            = True

X_FRAME_OPTIONS                 = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF     = True
SECURE_BROWSER_XSS_FILTER       = True

SECURE_REFERRER_POLICY          = 'strict-origin-when-cross-origin'

PERMISSIONS_POLICY = {
    'geolocation': [],
    'camera': [],
    'microphone': [],
    'payment': [],
}

STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_ROOT  = BASE_DIR / 'media'

MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
}

ADMINS = [('Admin', os.environ.get('ADMIN_EMAIL', 'admin@dos-mukasan.kz'))]
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django_errors.log',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file'],
            'level': 'ERROR',
            'propagate': True,
        },
    },
}
