# home/migrations/why.md

Django schema migrations for the `home` app, applied locally with `manage.py migrate`. Do not edit an
applied migration; create a new one with `manage.py makemigrations home`.

| File | What / why |
| --- | --- |
| `__init__.py` | Marks the package; empty. |
| `0001_initial.py` | Initial migration creating `ContactMessage` (`name`, `email`, `phone`, `message`, `created_at`) with newest-first ordering and admin verbose names. |
| `why.md` | This file. |
