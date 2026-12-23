# home/static/home/fonts/why.md

Self-hosted woff2 files (Latin + Persian) declared via `@font-face` in `css/input.css`. No Google Fonts,
no CDN.

| File | What / why |
| --- | --- |
| `bricolage-grotesque-latin.woff2` | Bricolage Grotesque variable weight 400–800, normal style. Used as `font-display` (headings, buttons, labels). |
| `dm-sans-latin.woff2` | DM Sans variable weight 400–700, normal. Body/UI font (`font-sans` and default body). |
| `instrument-serif-regular-latin.woff2` | Instrument Serif 400 normal. Decorative serif headings/kickers (`font-serif`). |
| `instrument-serif-italic-latin.woff2` | Instrument Serif 400 italic. Kickers and serif italic accents. |
| `vazirmatn-arabic-latin.woff2` | Vazirmatn variable weight 100–900 (Arabic + Latin). Persian body/UI font under `:lang(fa)`. |
| `lalezar-arabic.woff2` | Lalezar 400 (Arabic). Persian display font for headings/buttons under `:lang(fa)` (`font-display`). |
| `licenses/` | Required license texts (see its own `why.md`). |
| `why.md` | This file. |

Wiring: `input.css` declares all six `@font-face` rules and switches the `--font-sans` /
`--font-display` / `--font-serif` stacks (plus body/heading letter-spacing and line-height) under
`:lang(fa)`. The Latin faces stay loaded for the intentionally-English bits (prompt text, sample chat,
stamp, wordmark).
