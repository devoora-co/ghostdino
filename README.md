# GhostDino

Home page for **GhostDino**, an AI English speaking teacher with 66 million years of patience.
Built with Django, HTMX, Alpine.js, and Tailwind CSS. No build step is required to run it: the
compiled stylesheet, fonts, and vendor scripts are all committed.

## Run it

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py runserver
```

On macOS or Linux, activate with `source .venv/bin/activate` instead. Then open
<http://127.0.0.1:8000/>. The root redirects to your language (`/en/` or `/fa/`), and the header has
a switcher between English and Persian (right-to-left). If port 8000 is already taken on your
machine, pick another one: `python manage.py runserver 8123`.

## What is on the page

- **Header** with anchors to the three real sections, a light/dark switch, and a mobile menu.
- **Bilingual English / Persian** with full RTL layout and self-hosted Persian fonts (Vazirmatn and
  Lalezar).
- **Hero** with the GhostDino artwork, layered parallax, and entrance choreography.
- **What is GhostDino?** (`#idea`), including a sample practice session (`#how`) and a warm-up
  prompt booth (`#practice`).
- **Footer** with the final call to action and the oversized wordmark.
- **Light and dark themes** that follow the operating system on first visit, then remember the
  visitor's choice in `localStorage`.
- **Warm-up prompt booth**: pressing *Deal me another* fetches a fresh prompt through HTMX from
  `GET /<lang>/prompt/?not=<current id>`, with loading, error, and no-immediate-repeat handling.

## Project map

```
ghostdino/                  Django project settings and root URLs
locale/
  fa/LC_MESSAGES/           Persian translation catalogs (django.po source, django.mo compiled)
home/
  views.py                  Home page, language-root redirect, and the /<lang>/prompt/ HTMX fragment
  prompts.py                Speaking prompts and "Dino's nudges"
  urls.py                   App routes (mounted under /en/ and /fa/)
  tests.py                  View, prompt data, redirect, and Persian checks
  templates/home/
    index.html              The whole page
    partials/
      prompt_card.html      HTMX-swapped prompt ticket
      theme_toggle.html     Shared sun/moon button
  static/home/
    css/input.css           Tailwind source + design tokens and components
    css/site.css            Compiled stylesheet (generated)
    js/app.js               Theme state, mobile menu, scroll reveal, parallax, HTMX feedback
    js/vendor/              Self-hosted htmx and Alpine.js
    fonts/                  Self-hosted Bricolage Grotesque, DM Sans, Instrument Serif,
                            Vazirmatn, Lalezar
    img/                    Generated GhostDino artwork, emblem, optimised WebP variants, favicons
```

## Editing styles

Node is only needed when changing styles.

```powershell
npm install
npm run css:build   # one-off minified build
npm run css:watch   # rebuild on change while developing
```

Tailwind scans `home/templates` and `home/static/home/js/app.js` (configured at the top of
`home/static/home/css/input.css`). Design tokens live in the `:root`, `.dark`, and `.on-night`
blocks of that file.

## Checks

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
```

## Notes for later

- There is no database yet; the home page and prompt booth are stateless. When accounts arrive,
  add `DATABASES` plus the auth/sessions/admin apps in `ghostdino/settings.py`.
- The prompt booth is the only live interaction on the page. The sample chat is illustrative, and
  the copy in the prompt panel says the full practice room is still hatching.
- For deployment, set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, and `DJANGO_ALLOWED_HOSTS`, then run
  `python manage.py collectstatic`.
- Artwork was generated with the image model and saved in `home/static/home/img`.
- The font families are self-hosted under the SIL Open Font License; their license texts live in
  `home/static/home/fonts/licenses/`.
- Translations live in `locale/fa/LC_MESSAGES/django.po` (compiled to `django.mo`). English is the
  source language, so there is no `locale/en/`. Recompile with `python manage.py compilemessages`
  once gettext is available, or with `polib` (see `locale/why.md`).
