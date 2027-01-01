# GhostDino

Home page, sign-in page, user panel and contact page for **GhostDino**, an AI English speaking teacher with 66
million years of patience. Built with Django, HTMX, Alpine.js, and Tailwind CSS, with the admin area
themed by django-unfold. No build step is required to run it: the compiled stylesheet, fonts, and
vendor scripts are all committed.

## Run it

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

On macOS or Linux, activate with `source .venv/bin/activate` instead. Then open
<http://127.0.0.1:8000/>. The root redirects to your language (`/en/` or `/fa/`), and the header has
a switcher between English and Persian (right-to-left). If port 8000 is already taken on your
machine, pick another one: `python manage.py runserver 8123`.

## What is on the page

- **Header** with the language switcher, a light/dark switch, the sign-in/panel CTA, and a mobile menu.
- **Bilingual English / Persian** with full RTL layout and self-hosted fonts: Vazirmatn for all
  body/UI text, with Lalezar (Persian) and Bricolage Grotesque (English) for big headings only.
- **Hero** with a giant GhostDino wordmark, the Dino explorer cutout peeking in from the left and then the right (mirrored) before gliding smoothly into place in front and gently breathing, with an inverted-colour SVG thinking cloud above his head (“Look who’s there.” → “What a great day to start.” → “Hooray! We’re gonna start a journey together.”), the Persian subtitle “انگلیسی، این بار با طعم ماجراجویی!”, and one call to action.
- **Only the header, hero, and footer** are rendered on the homepage; the old body sections are gone.
- **Footer** with the final call to action and the oversized wordmark.
- **Light and dark themes** that follow the operating system on first visit, then remember the
  visitor's choice in `localStorage`.
- **Warm-up prompt endpoint**: `GET /<lang>/prompt/?not=<current id>` still returns a prompt fragment
  with no-immediate-repeat handling; the homepage no longer renders the booth.
- **Sign-in page** (`/en/login/`, `/fa/login/`): split storybook layout with a Dino illustration,
  username-or-email login, show/hide password, both themes, and Persian RTL. Logout is POST-only at
  `/<lang>/logout/`.
- **User panel** (`/en/panel/`, `/fa/panel/`): login required; a docked sidebar (right in Persian,
  left in English) with one room tab (Speaking) and an account chip at the bottom. Clicking the chip
  opens a small popup with User information and Settings, which switch the main screen: account
  details plus a generated picture for User information, and a generated placeholder picture for
  Settings and Speaking. The header has a POST-only sign out button, and the header CTA becomes
  "My panel" when logged in.
- **Contact page** (`/en/contact/`, `/fa/contact/`): a "Say hello" form (name, email, optional phone,
  message) with a Dino-with-book illustration, success confirmation banner and Persian RTL; messages
  are saved as `ContactMessage` rows and listed in the admin.
- **Admin** (`/admin/`): Django admin themed with django-unfold: GhostDino header, logo and
  favicon, warm cream/ink and lime palette, sidebar shortcuts to Users, Groups and the home page,
  and the login illustration. Staff/superuser accounts only.

## Project map

```
ghostdino/                  Django project settings and root URLs
locale/
  fa/LC_MESSAGES/           Persian translation catalogs (django.po source, django.mo compiled)
home/
  models.py                 ContactMessage stored from the contact page
  admin.py                  ContactMessage admin list/search
  views.py                  Home page, user panel, language-root redirect, and the /<lang>/prompt/ HTMX fragment
  prompts.py                Speaking prompts and "Dino's nudges"
  forms.py                  LoginForm (username or email) and ContactForm for the contact page
  urls.py                   App routes (mounted under /en/ and /fa/)
  tests.py                  View, prompt data, redirect, Persian, login and contact checks
  templates/home/
    index.html              The whole page
    login.html              Sign-in page
    panel.html              User panel (login required)
    contact.html            Contact page
    partials/
      prompt_card.html      HTMX-swapped prompt ticket
      theme_toggle.html     Shared sun/moon button
  static/home/
    css/input.css           Tailwind source + design tokens and components
    css/site.css            Compiled stylesheet (generated)
    js/app.js               Theme state, mobile menu, scroll reveal, password toggle, HTMX feedback, panel tabs
    js/vendor/              Self-hosted htmx and Alpine.js
    fonts/                  Self-hosted Bricolage Grotesque, DM Sans, Instrument Serif,
                            Vazirmatn, Lalezar
    img/                    Generated GhostDino artwork, emblem, tea/login/panel/contact illustrations, room pictures, WebP variants, favicons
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

- Accounts use Django's built-in auth with SQLite (`db.sqlite3`, gitignored). Run
  `python manage.py migrate` once, then create an account with `python manage.py createsuperuser`
  (or `python manage.py shell`). Django admin is at `/admin/`; signup and password reset are not
  wired up yet. The admin is themed with `django-unfold` (configured in the `UNFOLD` block of
  `ghostdino/settings.py`).
- The homepage is now a landing shell (header, hero, footer). The prompt endpoint and its partial
  remain in the codebase for when the body sections return.
- For deployment, set `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=0`, `DJANGO_ALLOWED_HOSTS` and
  `DJANGO_CSRF_TRUSTED_ORIGINS` (comma-separated origins when serving over HTTPS behind a reverse
  proxy), then run `python manage.py collectstatic`.
- Artwork was generated with the image model and saved in `home/static/home/img`.
- The font families are self-hosted under the SIL Open Font License; their license texts live in
  `home/static/home/fonts/licenses/`.
- Translations live in `locale/fa/LC_MESSAGES/django.po` (compiled to `django.mo`). English is the
  source language, so there is no `locale/en/`. Recompile with `python manage.py compilemessages`
  once gettext is available, or with `polib` (see `locale/why.md`).
