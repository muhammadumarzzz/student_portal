"""
Student Portal - sozlamalar.

Bu fayl asosan tayyor. Faqat AUTH bilan bog'liq 3 ta TODO bor —
ularni README'dagi QADAM'larga yetganda bajarasiz.
"""
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# XAVFSIZLIK (TZ 10): bu kalit GitHubga chiqmasin, production'da almashtiring.
SECRET_KEY = 'django-insecure-student-portal-o-quv-kaliti'

# DEBUG faqat development uchun True (TZ 10).
DEBUG = True
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Bizning ilovalar:
    'accounts',
    'courses',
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

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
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

WSGI_APPLICATION = 'config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Tashkent'
USE_I18N = True
USE_TZ = True

STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'static']

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# ============================================================
#  AUTH SOZLAMALARI — TODO'lar (README'dagi QADAM raqamlari)
# ============================================================

# TODO (QADAM 1): CustomUser modelini yozgach, quyidagi qatorni OCHING
# (README 1-qadamdagi NAMUNA'ga qarang). Model yozilmasdan ochsangiz xato beradi!
# AUTH_USER_MODEL = 'accounts.CustomUser'

# TODO (QADAM 5): Login/Logout yo'naltirishlari (TZ 3-bo'lim).
# README 5-qadamdagi NAMUNA bo'yicha quyidagi 3 qatorni yozing:
#   LOGIN_URL = ...
#   LOGIN_REDIRECT_URL = ...
#   LOGOUT_REDIRECT_URL = ...

# TODO (QADAM 10): Password reset uchun email konsolga chiqsin (TZ 7-bo'lim).
# README 10-qadamdagi NAMUNA bo'yicha EMAIL_BACKEND qatorini yozing.

AUTH_USER_MODEL = 'accounts.CustomUser'

LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "home"
LOGOUT_REDIRECT_URL = "login"

LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/accounts/login/'

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"