# root/why.md

Repository root for the GhostDino home page. Top-level files configure the project, its Python and
Node dependencies, and Git; the code lives in `ghostdino/` (Django project) and `home/` (the one app).

| File | What / why |
| --- | --- |
| `assistant.md` | Working guide for AI agents: stack, constraints, commands, and the rule that every folder keeps an up-to-date `why.md` covering every file. Read first. |
| `why.md` | This file. |
| `README.md` | Human overview: how to run, what is on the page, project map, CSS build, checks and deployment notes. |
| `design.md` | Measured design system spec from `antislop-pixel`: design read/dials, light/dark/on-night tokens, verified contrast pairs, typography, radii, shadows, components, states/motion, copy rules and accessibility baseline. Keep in sync when tokens or component styles change on purpose. |
| `manage.py` | Standard Django entry point (`DJANGO_SETTINGS_MODULE=ghostdino.settings`). Used for `runserver`, `check`, `test`, `collectstatic`. |
| `requirements.txt` | Python dependencies: `Django==6.1.4` and `django-unfold==0.113.0` (admin theme). Installed into `.venv`. |
| `package.json` | Node metadata for the Tailwind CLI only: `css:build` (minified one-off) and `css:watch`. |
| `package-lock.json` | Lockfile for the Tailwind 4 CLI dev dependencies. Do not edit by hand. |
| `.gitignore` | Ignores `.venv/`, `__pycache__/`, `*.py[cod]`, `node_modules/`, `staticfiles/`, `dsh-image-gen/`, `.antislop-pixel/` (capture debug artifacts), `.DS_Store`, `.env`, `*.sqlite3`, `pnpm-lock.yaml` (local pnpm install noise; npm uses `package-lock.json`). |
| `db.sqlite3` (ignored) | Local SQLite database created by `manage.py migrate`; holds Django accounts, sessions and contact messages. Never commit it. |

Folders: `ghostdino/` (project), `home/` (app), `locale/` (Persian translation catalogs),
`preview/` (screenshots), plus generated/ignored `.venv/`, `node_modules/`, `dsh-image-gen/`
(original generated artwork, not committed), `.antislop-pixel/` (capture debug files).
