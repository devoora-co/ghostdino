# assistant.md: GhostDino working guide for AI agents

Read this file, then the `why.md` in the folder you are touching, before changing anything.

## Project in one breath

GhostDino is the landing page, sign-in page, user panel and contact page for an AI English speaking teacher named
**Dino** (formerly Boo). Django 6.1 renders the home page, the login page, the user panel, the contact
page, the themed admin, and an HTMX prompt fragment. Alpine.js handles theme, mobile menu and scroll state. Tailwind CSS v4 compiles
`home/static/home/css/input.css` to the committed `site.css`. A small SQLite database stores Django
accounts, sessions and contact messages (`home.models.ContactMessage`); there is no JS framework and no
bundler for JS.

## Stack and hard constraints

- Python 3.14 in `.venv`; dependencies are `Django==6.1.4` and `django-unfold==0.113.0` (admin theme)
  in `requirements.txt`.
- HTMX 2.0.7 and Alpine.js 3.15.0 are self-hosted minified files in `home/static/home/js/vendor/`.
  Do not switch to a CDN and do not add npm runtime dependencies.
- Tailwind 4.3.5 CLI via `package.json` devDependencies. After any template/class change run
  `npm run css:build` (or `cmd /c "npm run css:build"` on Windows) so `site.css` stays in sync.
- Fonts are self-hosted woff2 in `home/static/home/fonts/` with OFL license files in `licenses/`.
  Never load Google Fonts.
- Accounts use Django's built-in auth, sessions and SQLite (`db.sqlite3`, gitignored; run
  `manage.py migrate` first). Login is `home/templates/home/login.html` + `home/forms.py::LoginForm`
  (username or email) wired through `LoginView`/`LogoutView` in `home/urls.py` under
  `/en/login/` and `/fa/login/`. The user panel is `/en/panel/` and `/fa/panel/`
  (`views.panel`, `@login_required`, `home/templates/home/panel.html`): a docked sidebar with one
  room tab (Speaking) and an account chip at the bottom that opens a small popup (User information,
  Settings) switching the main screen (Alpine `panelTabs`, `.panel-*` components). User information
  shows account details and the `room-info` picture; Settings and Speaking show their placeholder
  pictures. Sign out is POST-only.
  The home header's CTA links to the login page ("Try a warm-up") when anonymous or to the panel
  ("My panel") when logged in (`user`
  from the auth context processor). Sign out lives on the panel header. There is no signup or
  password reset yet; create accounts with `manage.py createsuperuser` or the shell.
- The contact page is `/en/contact/` and `/fa/contact/` (`views.contact`,
  `home/templates/home/contact.html`, `home/forms.py::ContactForm`): name, email, optional phone and
  message are validated and saved as `ContactMessage`; a translated success message is shown after
  the redirect, and rows are searchable in the admin (`home/admin.py::ContactMessageAdmin`). Run
  `manage.py migrate` after pulling (migration `home/migrations/0001_initial.py`).
- Django admin (`/admin/`, staff/superuser only) is themed with `django-unfold`: `"unfold"` must
  stay first in `INSTALLED_APPS`; branding, colors, sidebar and login image live in the `UNFOLD`
  dict at the bottom of `ghostdino/settings.py` (sidebar links are plain paths, Home has
  `active: False`). Don't add new auth apps unless the task requires them.
- The site is bilingual: English (`/en/`) and Persian (`/fa/`, RTL). Templates use `{% translate %}` /
  `{% blocktranslate %}`, `LocaleMiddleware` picks the language from the URL prefix, and `/` redirects
  to the visitor's language. Persian catalogs live in `locale/fa/LC_MESSAGES/` (`.po` source + compiled
  `.mo`). Prompt text/tips and the sample chat stay English on purpose and carry `lang="en" dir="ltr"`.
- The visual identity is storybook-print: cream/indigo, chartreuse `#c7d93f` and coral `#ff8667`
  accents, serif italic kickers, footprint symbol `#dino-track`, hard offset shadows, grain overlay,
  light/dark themes plus permanent night islands (`.on-night`). Do not uppercase-track eyebrows,
  do not add endless CSS animations, and do not replace the design tokens with raw hex values.
- Type roles: Vazirmatn is the body/UI font for every non-display text in both languages.
  `font-display` is reserved for big headings and wordmarks only (Lalezar in Persian, Bricolage
  Grotesque in English); Instrument Serif stays for English editorial italic/kickers.

## Commands

```powershell
.\.venv\Scripts\python.exe manage.py check
.\.venv\Scripts\python.exe manage.py test
.\.venv\Scripts\python.exe manage.py runserver 127.0.0.1:8123   # 8000 is often taken locally
npm run css:build
npm run css:watch
```

Restart the dev server after template edits when template caching is on.

## Rules for AI agents

1. **Read before writing.** Read `assistant.md`, the nearest `why.md`, and every file you will touch.
2. **Keep this repo documented with `why.md` files.**
   - Every folder in the project must contain a `why.md`: root, `ghostdino/`, `home/`, each
     `home/` subfolder, template folders, static asset folders, and any new folder you create.
   - `why.md` explains the folder's purpose and lists **every file** in it: what the file is, why it
     exists, how it works, and anything an agent must not break. For asset folders, describe groups
     of files (e.g. generated variants, vendor bundles) and their naming scheme.
   - **When you create a new file or folder, add or update its folder's `why.md` in the same change.**
   - **When you edit any file, update its entry in that folder's `why.md` if behaviour, purpose,
     structure, or constraints changed.** Stale docs are bugs.
   - Ignore generated/dependency folders when documenting: `.venv/`, `node_modules/`, `__pycache__/`,
     `staticfiles/`, `dsh-image-gen/`, `.git/`.
3. **Never hand-edit generated files.** `home/static/home/css/site.css` is compiled from `input.css`;
   `home/static/home/js/vendor/*` are upstream minified builds.
4. **Keep the design honest.** Don't fabricate product features in copy. The prompt booth says the full
   practice room is still hatching; the sample chat is labelled as a sample session.
5. **Change the smallest thing that works.** Reuse existing CSS components and tokens in `input.css`,
   and existing helpers in `app.js`. No new dependencies without a real need.
6. **ATm/UX checks that must keep passing:** keyboard focus visible, 44px mobile tap targets,
   no horizontal overflow from 320px to 1920px, reduced-motion respected, light and dark themes both
   readable, prompt loading/error/recovery works, and the existing tests in `home/tests.py` pass.
7. **Copy and naming:** the character is **Dino** everywhere (never "Boo"); the brand is **GhostDino**.
8. **Git:** `main` tracks `origin/main` at `https://github.com/devoora-co/ghostdino.git`. Only push
   when the user asks.

## Where things live

See `README.md` for the human overview and the `why.md` in each folder for the detailed file-by-file
map. Key entry points:

- `ghostdino/settings.py`: settings, middleware, template config, env-driven debug/hosts, and the
  `UNFOLD` admin theme config.
- `home/urls.py`, `home/views.py`, `home/prompts.py`, `home/forms.py`: routes, page + HTMX fragment,
  prompt data, login form.
- `home/templates/home/index.html`, `home/templates/home/login.html`,
  `home/templates/home/panel.html`, `home/templates/home/contact.html`: the home page, sign-in page,
  user panel and contact page.
- `home/static/home/css/input.css`: design tokens, components and keyframes (source of truth for styling).
- `home/static/home/js/app.js`: Alpine `site` and `panelTabs` components, prompt HTMX feedback, reveals, password toggle.
- `locale/fa/LC_MESSAGES/`: Persian translation catalog (`.po` + `.mo`); `locale/` has its own `why.md`.
- `design.md`: measured design system spec (tokens, contrast pairs, type, motion) from `antislop-pixel`.
