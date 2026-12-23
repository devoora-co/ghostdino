# home/templates/home/partials/why.md

Reusable template fragments with no page chrome. Included or swapped into `index.html`.

| File | What / why |
| --- | --- |
| `prompt_card.html` | Rendered by `views.prompt` for `GET /prompt/?not=<id>` and included by `index.html` for the first prompt. Root `.prompt-enter[data-prompt-id]` animates in after HTMX swaps it. Shows kind badge (`#dino-track` icon), "Prompt {id} of {count}", prompt text and "Dino's nudge" tip. All colours assume the `.on-night` prompt panel. |
| `theme_toggle.html` | Shared light/dark button used in three places; the caller passes `classes`. Alpine toggles the theme; accessible name is bound in JS because it depends on current state. |
| `why.md` | This file. |
