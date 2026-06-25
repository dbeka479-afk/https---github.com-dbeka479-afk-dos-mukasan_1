"""
Production settings — используется на сервере.
Запуск: python manage.py runserver --settings=dos_mukasan.settings_prod
или в wsgi.py: os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'dos_mukasan.settings_prod')
"""
import os
from .settings import *

# ── Безопасность ──────────────────────────────────────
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

# ── HTTPS / SSL ────────────────────────────────────────
SECURE_SSL_REDIRECT             = True
SECURE_PROXY_SSL_HEADER         = ('HTTP_X_FORWARDED_PROTO', 'https')

# HSTS: говорим браузеру всегда использовать HTTPS (1 год)
SECURE_HSTS_SECONDS             = 31_536_000
SECURE_HSTS_INCLUDE_SUBDOMAINS  = True
SECURE_HSTS_PRELOAD             = True

# Cookies только через HTTPS
SESSION_COOKIE_SECURE           = True
CSRF_COOKIE_SECURE              = True
SESSION_COOKIE_HTTPONLY         = True
CSRF_COOKIE_HTTPONLY            = True

# Защита от кликджекинга и MIME-sniffing
X_FRAME_OPTIONS                 = 'DENY'
SECURE_CONTENT_TYPE_NOSNIFF     = True
SECURE_BROWSER_XSS_FILTER       = True

# Политика реферера — не передаём полный URL при переходе на внешние сайты
SECURE_REFERRER_POLICY          = 'strict-origin-when-cross-origin'

# Ограничиваем доступ к API браузера
PERMISSIONS_POLICY = {
    'geolocation': [],
    'camera': [],
    'microphone': [],
    'payment': [],
}

# ── Статика ───────────────────────────────────────────
STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_ROOT  = BASE_DIR / 'media'

# WhiteNoise — раздача статики без nginx
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
}

# ── База данных (при необходимости замените на PostgreSQL) ──
# DATABASES = {
#     'default': {
#         'ENGINE':   'django.db.backends.postgresql',
#         'NAME':     os.environ.get('DB_NAME', 'dos_mukasan'),
#         'USER':     os.environ.get('DB_USER', 'postgres'),
#         'PASSWORD': os.environ.get('DB_PASSWORD', ''),
#         'HOST':     os.environ.get('DB_HOST', 'localhost'),
#         'PORT':     os.environ.get('DB_PORT', '5432'),
#     }
# }

# ── Логирование ошибок ────────────────────────────────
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
