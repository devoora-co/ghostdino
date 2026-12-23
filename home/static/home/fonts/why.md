# home/static/home/fonts/why.md

Self-hosted Latin woff2 files declared via `@font-face` in `css/input.css`. No Google Fonts, no CDN.

| File | What / why |
| --- | --- |
| `bricolage-grotesque-latin.woff2` | Bricolage Grotesque variable weight 400–800, normal style. Used as `font-display` (headings, buttons, labels). |
| `dm-sans-latin.woff2` | DM Sans variable weight 400–700, normal. Body/UI font (`font-sans` and default body). |
| `instrument-serif-regular-latin.woff2` | Instrument Serif 400 normal. Decorative serif headings/kickers (`font-serif`). |
| `instrument-serif-italic-latin.woff2` | Instrument Serif 400 italic. Kickers and serif italic accents. |
| `licenses/` | Required license texts (see its own `why.md`). |
| `why.md` | This file. |

Caveat for future i18n: these fonts cover Latin only; Persian text needs a Persian font family
(e.g. Vazirmatn) added here and wired under `:lang(fa)`.
