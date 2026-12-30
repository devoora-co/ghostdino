# home/static/home/fonts/why.md

Self-hosted woff2 files (Latin + Persian) declared via `@font-face` in `css/input.css`. No Google Fonts,
no CDN.

| File | What / why |
| --- | --- |
| `bricolage-grotesque-latin.woff2` | Bricolage Grotesque variable weight 400–800, normal style. English display font for big headings/wordmarks (`font-display`). |
| `dm-sans-latin.woff2` | DM Sans variable weight 400–700, normal. Legacy fallback face (no longer the body/UI font; Vazirmatn is). |
| `instrument-serif-regular-latin.woff2` | Instrument Serif 400 normal. Decorative serif headings/kickers (`font-serif`). |
| `instrument-serif-italic-latin.woff2` | Instrument Serif 400 italic. Kickers and serif italic accents. |
| `vazirmatn-arabic-latin.woff2` | Vazirmatn variable weight 100–900 (Arabic + Latin). Body/UI font for every non-display text in both languages (`font-sans` and default body). |
| `lalezar-arabic.woff2` | Lalezar 400 (Arabic). Persian fantasy display font for big headings/wordmarks under `:lang(fa)` (`font-display`). |
| `licenses/` | Required license texts (see its own `why.md`). |
| `why.md` | This file. |

Wiring: `input.css` declares all six `@font-face` rules. `--font-sans` is Vazirmatn in both languages.
`--font-display` is Lalezar under `:lang(fa)` and Bricolage Grotesque under `:lang(en)`, reserved for
big headings/wordmarks; `--font-serif` is Instrument Serif under `:lang(en)` and Vazirmatn under
`:lang(fa)`. Because the overrides are element-scoped, English islands marked `lang="en"` inside the
Persian page keep the Latin stacks (prompt text, sample chat, wordmarks). `:where(body *):lang(fa)` zeroes
letter-spacing and `h1:lang(fa)`–`h3:lang(fa)` raise heading line-height.
