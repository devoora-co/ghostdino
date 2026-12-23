# ghostdino/why.md

Django project package. Holds settings, root URL wiring and the WSGI/ASGI entry points. There is one
app, `home`, mounted at the root URL.

| File | What / why |
| --- | --- |
| `__init__.py` | Marks the package; intentionally empty. |
| `settings.py` | Project configuration. `BASE_DIR`; env-driven `SECRET_KEY` (`DJANGO_SECRET_KEY`), `DEBUG` (`DJANGO_DEBUG=0` disables), `ALLOWED_HOSTS` (`DJANGO_ALLOWED_HOSTS`, comma separated, defaults to `127.0.0.1,localhost`). `INSTALLED_APPS` = staticfiles + home; middleware = Security + Common only (no sessions/auth, no DB). Templates use app dirs and only the `request` context processor. `LANGUAGE_CODE="en-us"`, `TIME_ZONE="UTC"`, `USE_I18N=False`, `USE_TZ=False`. Static served from `STATIC_URL="static/"`, collected to `staticfiles/`. No `DATABASES` on purpose — the page is stateless. |
| `urls.py` | Root URLconf; includes `home.urls` at `""` so the home page is `/` and the fragment is `/prompt/`. |
| `wsgi.py` | Production WSGI entry point (`ghostdino.wsgi:application`) using `get_wsgi_application`. |
| `asgi.py` | ASGI entry point (`ghostdino.asgi:application`) for async servers if needed later. |
| `why.md` | This file. |

Note: during local development the dev server may run on port 8123 because 8000 is used by another
app on this machine; that is not encoded in settings.
