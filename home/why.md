# home/why.md

The only Django app. Renders the GhostDino landing page and the HTMX prompt fragment. Stateless:
no models, no database, no admin. URLs are namespaced as `home`.

| File | What / why |
| --- | --- |
| `__init__.py` | Marks the package; empty. |
| `apps.py` | `HomeConfig` (`name = "home"`), registered via `"home"` in `INSTALLED_APPS`. |
| `urls.py` | `app_name = "home"`. Mounted under `i18n_patterns` in the project URLconf: `/en/` or `/fa/` → `views.home` (`home:home`); `/en/prompt/` or `/fa/prompt/` → `views.prompt` (`home:prompt`). `reverse()` returns the language-prefixed form for the active language. |
| `views.py` | `_pick_prompt(exclude)` filters `PROMPTS` by string id, falls back to the full list if the exclusion leaves nothing, and picks with `secrets.choice` (cryptographic randomness, no repeat bias). `root(request)` redirects `/<language>/` using `get_language_from_request`, falling back to `settings.LANGUAGE_CODE` for unknown codes. `home(request)` renders `home/index.html` with `prompt` and `prompt_count=len(PROMPTS)`. `prompt(request)` is GET-only (`@require_GET`) and renders only `home/partials/prompt_card.html`, excluding `?not=<id>` so "Deal me another" never repeats the current ticket. |
| `prompts.py` | The 10 warm-up speaking prompts: list of dicts with `id` (1–10), `kind` (short label wrapped in `gettext_lazy`, translated per language), `text` (the task, always English) and `tip` ("Dino's nudge", always English). Edit copy here; tests verify unique ids and non-empty fields. |
| `tests.py` | `SimpleTestCase` checks (8 tests): prompt data integrity; home page renders initial prompt, H1 copy and `hx-get="/en/prompt/"`; fragment excludes the current id for every prompt and never renders the full page; unknown `not` still returns a prompt; POST to the prompt endpoint returns 405; `/` redirects to `/en/`; Persian `/fa/` renders `lang="fa" dir="rtl"`, translated H1 and `hx-get="/fa/prompt/"`; Persian fragment excludes the current id. |
| `why.md` | This file. |

Folders: `templates/` (page + partials), `static/` (CSS, JS, fonts, images). Translations live outside the
app in `locale/` (see its `why.md`).
