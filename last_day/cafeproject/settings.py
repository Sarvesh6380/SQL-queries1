from pathlib import Path
import os

import dj_database_url
from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent
ON_VERCEL = bool(os.environ.get("VERCEL"))

SECRET_KEY = os.environ.get("SECRET_KEY", "local-development-key-change-before-deploy")
DEBUG = os.environ.get("DEBUG", "False").lower() == "true"

if ON_VERCEL and not os.environ.get("SECRET_KEY"):
    raise ImproperlyConfigured("Set SECRET_KEY in the Vercel project environment variables.")

ALLOWED_HOSTS = ["127.0.0.1", "localhost", ".vercel.app"]
CSRF_TRUSTED_ORIGINS = ["https://*.vercel.app"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "rest_framework",
    "cafe",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "cafeproject.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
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

WSGI_APPLICATION = "cafeproject.wsgi.application"


def database_config_from_url(url):
    database_config = dj_database_url.parse(
        url,
        conn_max_age=600,
        conn_health_checks=True,
    )
    if database_config["ENGINE"] == "django.db.backends.mysql":
        options = database_config.setdefault("OPTIONS", {})
        ssl_mode = options.pop("ssl-mode", "").upper()
        if ssl_mode == "REQUIRED":
            options["ssl"] = {"check_hostname": False}
        elif ssl_mode == "VERIFY_CA":
            options["ssl_verify_cert"] = True
        elif ssl_mode == "VERIFY_IDENTITY":
            options["ssl_verify_cert"] = True
            options["ssl_verify_identity"] = True
        elif ssl_mode == "DISABLED":
            options["ssl_disabled"] = True
        elif ssl_mode and ssl_mode != "PREFERRED":
            raise ImproperlyConfigured(f"Unsupported MySQL ssl-mode: {ssl_mode}")
    return database_config


database_url = os.environ.get("DATABASE_URL")
if ON_VERCEL and not database_url:
    raise ImproperlyConfigured(
        "Set DATABASE_URL to a persistent MySQL database in the Vercel environment variables."
    )

if database_url:
    DATABASES = {"default": database_config_from_url(database_url)}
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.sqlite3",
            "NAME": BASE_DIR / "db.sqlite3",
        }
    }

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = "Asia/Kolkata"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MAILERS = {
    "default": {
        "BACKEND": "django.core.mail.backends.console.EmailBackend",
    },
}

STORAGES = {
    "staticfiles": {
        "BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage",
    },
}

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
