# home/templates/home/partials/why.md

Reusable template fragments with no page chrome. Included or swapped into `index.html`.

| File | What / why |
| --- | --- |
| `prompt_card.html` | Loads `i18n`. Rendered by `views.prompt` for `GET /<lang>/prompt/?not=<id>` and included by `index.html` for the first prompt. Root `.prompt-enter[data-prompt-id]` animates in after HTMX swaps it. Shows translated kind badge (`#dino-track` icon), translated "Prompt {id} of {total}", and placeholders are passed through `{% blocktranslate with id=prompt.id total=prompt_count %}`. Prompt text (`font-display`) and tip (`font-sans`) are `lang="en" dir="ltr"`, stay English, and keep the Latin font stacks on the Persian page; "Dino’s nudge" pill is translated. All colours assume the `.on-night` prompt panel. |
| `hero_character.html` | Inline SVG of Dino the explorer (`viewBox="0 0 640 863"`, `role="img"` with translated title). ~1050 traced body `<path>`s (first has `id="dino-body"`, also used by `clipPath#dino-body-clip`), then a `[data-dino-face]` group clipped to the body: two `.dino-cheek` ellipses, two `.dino-eye` groups (`data-dino-eye`) each with a gradient iris, `[data-dino-pupil]` group carrying `data-max-x`/`data-max-y` (max pupil travel in SVG units) and a fixed highlight ellipse, and `[data-dino-mouth]` (mouth + tongue paths). `app.js` moves pupils toward the pointer, blinks and smiles on hover via `.is-blinking`/`.is-smiling`; don't rename those hooks. |
| `theme_toggle.html` | Loads `i18n`. Shared light/dark button used in three places; the caller passes `classes`. Alpine toggles the theme; static translated `aria-label`/`title` fallback works without JS, and `data-light-label`/`data-dark-label` (translated) feed the dynamic `:aria-label`/`:title` bindings. |
| `why.md` | This file. |
