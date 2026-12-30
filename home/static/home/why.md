# home/static/home/why.md

Namespace folder for GhostDino's static assets, referenced from templates as
`{% static 'home/...' %}` and from CSS as relative `../fonts/...`.

| Folder | Contains |
| --- | --- |
| `css/` | Tailwind source `input.css` and compiled `site.css`. |
| `js/` | `app.js` (site behaviour) and `vendor/` (self-hosted HTMX + Alpine). |
| `fonts/` | Self-hosted woff2 fonts (Vazirmatn for all body/UI text; Lalezar + Bricolage Grotesque for big headings only; Instrument Serif for English italic accents; DM Sans kept as fallback) + OFL licenses. |
| `img/` | Optimised GhostDino artwork, emblem, tea and login illustrations, favicons. |

Rebuild styles with `npm run css:build` after changing templates or `input.css`. Never hand-edit
`site.css`.
