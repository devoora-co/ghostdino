# ghostdino/why.md

Django project package. Holds settings, root URL wiring and the WSGI/ASGI entry points. There is one
app, `home`, mounted at the root URL.

| File | What / why |
| --- | --- |
| `__init__.py` | Marks the package; intentionally empty. |
| `settings.py` | Project configuration. `BASE_DIR`; env-driven `SECRET_KEY` (`DJANGO_SECRET_KEY`), `DEBUG` (`DJANGO_DEBUG=0` disables), `ALLOWED_HOSTS` (`DJANGO_ALLOWED_HOSTS`, comma separated, defaults to `127.0.0.1,localhost`), `CSRF_TRUSTED_ORIGINS` (`DJANGO_CSRF_TRUSTED_ORIGINS`, comma separated, default empty) and `SECURE_PROXY_SSL_HEADER=("HTTP_X_FORWARDED_PROTO","https")` for HTTPS behind the production reverse proxy. `INSTALLED_APPS` = unfold + staticfiles + admin + auth + contenttypes + sessions + messages + home (unfold must stay first so its `AdminConfig` replaces `admin.site`); middleware = Security + Session + Locale + Common + Csrf + Authentication + Messages. Templates use app dirs with the `request`, `auth` and `messages` context processors (the header's CTA reads `user`; admin needs the last two). `DATABASES` is SQLite at `BASE_DIR / "db.sqlite3"` (gitignored) for accounts and sessions. `LOGIN_URL="home:login"`, `LOGIN_REDIRECT_URL="home:home"`, `LOGOUT_REDIRECT_URL="home:home"`. `LANGUAGE_CODE="en"`, `LANGUAGES=[("en","English"),("fa","Persian")]`, `LOCALE_PATHS=[BASE_DIR / "locale"]`, `TIME_ZONE="UTC"`, `USE_I18N=True`, `USE_TZ=False`. Static served from `STATIC_URL="static/"`, collected to `staticfiles/`. `UNFOLD` (django-unfold admin theme, at the bottom): site title "GhostDino admin", header "GhostDino", subheader "The practice room, behind the curtain", `SITE_URL="/"`, icon/logo/favicons from `home/img/emblem-128.webp`, `emblem-256.webp`, `favicon.ico` via `static()` lambdas, `COLORS` with warm cream→ink base and olive/lime primary ramps, `SIDEBAR` (search + all applications, Accounts: Users `/admin/auth/user/`, Groups `/admin/auth/group/`; Site: Home `/` with `active: False`), `LOGIN.image` `home/img/login-dino-960.webp`. |
| `urls.py` | Root URLconf. `/admin/` → Django admin (`admin.site.urls`, outside `i18n_patterns`); `""` → `home_views.root` (`name="root"`), which redirects to `/<lang>/` using the language middleware resolved from cookie/Accept-Language; then `i18n_patterns(path("", include("home.urls")))` mounts the app under `/en/` and `/fa/` so the home page is `/en/` or `/fa/`, the prompt fragment is `/en/prompt/` or `/fa/prompt/`, and the contact page is `/en/contact/` or `/fa/contact/`. `i18n_patterns` is imported from `django.conf.urls.i18n` (not `django.urls`). |
| `wsgi.py` | Production WSGI entry point (`ghostdino.wsgi:application`) using `get_wsgi_application`. |
| `asgi.py` | ASGI entry point (`ghostdino.asgi:application`) for async servers if needed later. |
| `why.md` | This file. |

Note: during local development the dev server may run on port 8123 because 8000 is used by another
app on this machine; that is not encoded in settings.
