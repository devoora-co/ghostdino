# home/why.md

The only Django app. Renders the GhostDino landing page and the HTMX prompt fragment. Stateless:
no models, no database, no admin. URLs are namespaced as `home`.

| File | What / why |
| --- | --- |
| `__init__.py` | Marks the package; empty. |
| `apps.py` | `HomeConfig` (`name = "home"`), registered via `"home"` in `INSTALLED_APPS`. |
| `urls.py` | `app_name = "home"`. `/` → `views.home` (`home:home`); `/prompt/` → `views.prompt` (`home:prompt`). |
| `views.py` | `_pick_prompt(exclude)` filters `PROMPTS` by string id, falls back to the full list if the exclusion leaves nothing, and picks with `secrets.choice` (cryptographic randomness, no repeat bias). `home(request)` renders `home/index.html` with `prompt` and `prompt_count=len(PROMPTS)`. `prompt(request)` is GET-only (`@require_GET`) and renders only `home/partials/prompt_card.html`, excluding `?not=<id>` so "Deal me another" never repeats the current ticket. |
| `prompts.py` | The 10 warm-up speaking prompts: list of dicts with `id` (1–10), `kind` (short label, e.g. Warm-up/Everyday/Opinion), `text` (the task) and `tip` ("Dino's nudge", a language hint). Edit copy here; tests verify unique ids and non-empty fields. |
| `tests.py` | `SimpleTestCase` checks: prompt data integrity; home page renders initial prompt, H1 copy and `hx-get="/prompt/"`; fragment excludes the current id for every prompt and never renders the full page; unknown `not` still returns a prompt; POST to `/prompt/` returns 405. |
| `why.md` | This file. |

Folders: `templates/` (page + partials), `static/` (CSS, JS, fonts, images).
