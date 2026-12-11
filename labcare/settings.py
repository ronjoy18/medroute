

import os
from pathlib import Path
from decouple import config, Csv
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration

# Session expires in seconds when "Remember Me" is checked (e.g., 30 days)
SESSION_COOKIE_AGE = 2592000  # 30 days
SESSION_EXPIRE_AT_BROWSER_CLOSE = False
DEBUG = config('DJANGO_DEBUG', default=False, cast=bool)
# Lock out after 5 consecutive failed attempts
AXES_FAILURE_LIMIT = 5
# Lockout duration in hours (cool-off period)
AXES_COOLOFF_TIME = 2  # 2 hours
# Track both username and client IP address combined
AXES_LOCKOUT_PARAMETERS = ["username", "ip_address"]
# Reset counter automatically on successful login
AXES_RESET_ON_SUCCESS = True
AUTHENTICATION_BACKENDS = [
    'axes.backends.AxesStandaloneBackend',
    'django.contrib.auth.backends.ModelBackend',
]
SENTRY_DSN = config('SENTRY_DSN', default='')

if SENTRY_DSN and not DEBUG:
    sentry_sdk.init(
        dsn=SENTRY_DSN,
        integrations=[DjangoIntegration()],
        # Adjust traces_sample_rate to capture performance metrics (10% sample)
        traces_sample_rate=0.1,
        # Mask sensitive patient parameters
        send_default_pii=False,
    )
# Tell Django to trust the LiteSpeed/Apache SSL reverse proxy header
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'http')
# Prevent cookies from being intercepted over plain HTTP
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

# Mitigate XSS attacks by blocking JavaScript access to session tokens
SESSION_COOKIE_HTTPONLY = True
CSRF_COOKIE_HTTPONLY = True

# Enforce strict cross-site request handling
SESSION_COOKIE_SAMESITE = 'Lax'
CSRF_COOKIE_SAMESITE = 'Lax'

# HTTP Strict Transport Security (HSTS) - Tells browsers to only connect via HTTPS
SECURE_HSTS_SECONDS = 31536000  # 1 year
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Prevent content sniffing and clickjacking
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'
# Enforce HTTPS redirect
SECURE_SSL_REDIRECT = config('SECURE_SSL_REDIRECT', default=True, cast=bool)
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "django-insecure-Medroute-production-core-system-seed"
BASE_DIR = Path(__file__).resolve().parent.parent

# 1. Secret Key
SECRET_KEY = config('DJANGO_SECRET_KEY')

# 2. Debug Mode (cast to boolean automatically)


# 3. Allowed Hosts (parsed as a list from comma-separated string)
ALLOWED_HOSTS = config('DJANGO_ALLOWED_HOSTS', cast=Csv())

# 4. Database Configuration
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='3306'),
        'OPTIONS': {
            #'charset': 'utf8mb4',
            #'init_command': "SET sql_mode='STRICT_TRANS_TABLES'",
        },
    }
}
# settings.py
MPESA_ENVIRONMENT = "sandbox"  # Change to 'production' for live payments
MPESA_CONSUMER_KEY =config("MPESA_CONSUMER_KEY")
MPESA_CONSUMER_SECRET =config("MPESA_CONSUMER_SECRET")
MPESA_SHORTCODE = os.getenv("MPESA_SHORTCODE", "174379")  # Business ShortCode (Till or Paybill)
MPESA_PASSKEY =config("MPESA_PASSKEY")
MPESA_INITIATOR_PHONE = os.getenv("MPESA_INITIATOR_PHONE", "254793294189")  # Test phone for sandbox

# Daraja URLs
if MPESA_ENVIRONMENT == "production":
    MPESA_AUTH_URL = "https://api.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    MPESA_STK_URL = "https://api.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    MPESA_CALLBACK_BASE_URL = "https://medrouterrands.com"  # Must be a public HTTPS domain
else:
    MPESA_AUTH_URL = "https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials"
    MPESA_STK_URL = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
    # For local testing, use ngrok or your Render staging link
    MPESA_CALLBACK_BASE_URL = "https://medrouterrands.com"
ALLOWED_HOSTS = [
    '*',
    'medrouterrands.com',
    'www.medrouterrands.com',]  # Allows Render or any test domain to load the site

CSRF_TRUSTED_ORIGINS = [
    'https://medrouterrands.com',
    'https://www.medrouterrands.com',
    'https://*.onrender.com',
    'http://localhost:8000',
    'http://127.0.0.1:8000',
]
BASE_URL = "http://localhost:8000"
REF_URL = 'https://medrouterrands.com' 
      
INSTALLED_APPS = [    
    "django.contrib.admin",
    "django.contrib.auth",  
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    'django.contrib.sitemaps',
    'axes',
    "core.apps.CoreConfig",
]
TIME_ZONE = 'Africa/Nairobi'

AUTH_USER_MODEL = "core.User"

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",   
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
    "axes.middleware.AxesMiddleware",
]

ROOT_URLCONF = "labcare.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "labcare.wsgi.application"



REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ]
}

STATIC_URL = "/static/"
STATICFILES_DIRS = [BASE_DIR / "static"]
STATIC_ROOT = BASE_DIR / "staticfiles"
STORAGES = {
    "default": {
        "BACKEND": "django.core.files.storage.FileSystemStorage",
    },
    "staticfiles": {
        "BACKEND": "django.contrib.staticfiles.storage.StaticFilesStorage",
    },
}
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "mail.medrouterrands.com"
EMAIL_PORT = 465
EMAIL_USE_SSL = True
EMAIL_USE_TLS = False
EMAIL_HOST_USER = "info@medrouterrands.com"        # <--- REQUIRED for external delivery
EMAIL_HOST_PASSWORD = config("EMAIL_HOST_PASSWORD")
DEFAULT_FROM_EMAIL = "Medroute Errands <info@medrouterrands.com>"
SERVER_EMAIL = "info@medrouterrands.com"
COMPANY_ALERT_EMAIL = "info@medrouterrands.com"

USE_TZ = True
CSRF_COOKIE_HTTPONLY = False
CSRF_USE_SESSIONS = False
CSRF_COOKIE_SECURE = True
CSRF_COOKIE_SAMESITE = 'Lax'