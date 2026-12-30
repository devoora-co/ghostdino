# home/templates/home/partials/why.md

Reusable template fragments with no page chrome. Included or swapped into `index.html`.

| File | What / why |
| --- | --- |
| `prompt_card.html` | Loads `i18n`. Rendered by `views.prompt` for `GET /<lang>/prompt/?not=<id>` and included by `index.html` for the first prompt. Root `.prompt-enter[data-prompt-id]` animates in after HTMX swaps it. Shows translated kind badge (`#dino-track` icon, `font-sans`), translated "Prompt {id} of {total}" (`font-sans`), and placeholders are passed through `{% blocktranslate with id=prompt.id total=prompt_count %}`. Prompt text (`font-display`, big) and tip (`font-sans`) are `lang="en" dir="ltr"`, stay English, and keep the Latin font stacks on the Persian page; "Dino’s nudge" pill (`font-sans`) is translated. All colours assume the `.on-night` prompt panel. |
| `theme_toggle.html` | Loads `i18n`. Shared light/dark button used in three places; the caller passes `classes`. Alpine toggles the theme; static translated `aria-label`/`title` fallback works without JS, and `data-light-label`/`data-dark-label` (translated) feed the dynamic `:aria-label`/`:title` bindings. |
| `why.md` | This file. |
