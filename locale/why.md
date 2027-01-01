# locale/why.md

Translation catalogs. Django loads them via `LOCALE_PATHS = [BASE_DIR / "locale"]`.

| File | What / why |
| --- | --- |
| `why.md` | This file. |
| `fa/LC_MESSAGES/django.po` | Persian UI strings in gettext format. `msgid` values match the English source strings (with `%(name)s` placeholders for template variables); `msgstr` holds the Persian copy. |
| `fa/LC_MESSAGES/django.mo` | Compiled binary catalog read by Django at runtime. Regenerate after editing the `.po` file. |

Notes:

- English is the source language (`LANGUAGE_CODE = "en"`), so there is no `locale/en/` catalog.
- Prompt text and "Dino's nudge" tips in `home/prompts.py` stay English for now and are rendered inside `lang="en" dir="ltr"` elements; only prompt `kind` labels are translated.
- The sample chat in `index.html` is intentionally English (it demonstrates the teacher correcting English) and is marked `lang="en" dir="ltr"`.
- The Persian catalog also covers the login page (form labels, generic invalid-credentials error, show/hide password labels, the "no account yet" note, illustration alt text), the user panel (sidebar room tab, account popup items User information/Settings, tab titles/descriptions, "Preview", picture alt texts, placeholder captions, "My panel", sign out), and the home header's CTA links.
- It also covers the contact page (title/meta description, "Say hello", H1, lead copy, "Send a message", subtitle, field labels, phone validation error, success message, Dino alt text, "Ask me anything.").
- `.antislop-pixel/make_po.py` and `extract_messages.py` in the ignored debug folder generated these files with polib during the i18n pass; the committed `.po` and `.mo` are the source of truth for editing or recompiling later.
