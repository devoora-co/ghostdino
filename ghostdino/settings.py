import os
from pathlib import Path

from django.templatetags.static import static

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get(
    "DJANGO_SECRET_KEY", "django-insecure-ghostdino-local-dev-only-change-me"
)
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = [
    host.strip()
    for host in os.environ.get("DJANGO_ALLOWED_HOSTS", "127.0.0.1,localhost").split(",")
    if host.strip()
]
CSRF_TRUSTED_ORIGINS = [
    origin.strip()
    for origin in os.environ.get("DJANGO_CSRF_TRUSTED_ORIGINS", "").split(",")
    if origin.strip()
]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

INSTALLED_APPS = [
    "unfold",
    "django.contrib.staticfiles",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "home",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.locale.LocaleMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
]

ROOT_URLCONF = "ghostdino.urls"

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

WSGI_APPLICATION = "ghostdino.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

LOGIN_URL = "home:login"
LOGIN_REDIRECT_URL = "home:home"
LOGOUT_REDIRECT_URL = "home:home"

LANGUAGE_CODE = "en"
LANGUAGES = [
    ("en", "English"),
    ("fa", "Persian"),
]
LOCALE_PATHS = [BASE_DIR / "locale"]
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = False

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

UNFOLD = {
    "SITE_TITLE": "GhostDino admin",
    "SITE_HEADER": "GhostDino",
    "SITE_SUBHEADER": "The practice room, behind the curtain",
    "SITE_URL": "/",
    "SITE_ICON": lambda request: static("home/img/emblem-128.webp"),
    "SITE_LOGO": lambda request: static("home/img/emblem-256.webp"),
    "SITE_FAVICONS": [
        {
            "rel": "icon",
            "sizes": "any",
            "href": lambda request: static("home/img/favicon.ico"),
        },
    ],
    "COLORS": {
        "base": {
            "50": "#f7f0df",
            "100": "#f4eedf",
            "200": "#ece3d0",
            "300": "#d9cfb8",
            "400": "#b4a98f",
            "500": "#8a806b",
            "600": "#5c5777",
            "700": "#3c3759",
            "800": "#1d1a3a",
            "900": "#14112c",
            "950": "#0f0d20",
        },
        "primary": {
            "50": "#f6fadf",
            "100": "#eef5c2",
            "200": "#e0ec90",
            "300": "#c7d93f",
            "400": "#b3c632",
            "500": "#93a827",
            "600": "#6f821c",
            "700": "#55651a",
            "800": "#43511a",
            "900": "#38451b",
            "950": "#1c2509",
        },
    },
    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": "Accounts",
                "separator": True,
                "items": [
                    {
                        "title": "Users",
                        "icon": "person",
                        "link": "/admin/auth/user/",
                    },
                    {
                        "title": "Groups",
                        "icon": "group",
                        "link": "/admin/auth/group/",
                    },
                ],
            },
            {
                "title": "Site",
                "separator": True,
                "items": [
                    {
                        "title": "Home",
                        "icon": "home",
                        "link": "/",
                        "active": False,
                    },
                ],
            },
        ],
    },
    "LOGIN": {
        "image": lambda request: static("home/img/login-dino-960.webp"),
    },
}
