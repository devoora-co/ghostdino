# home/static/home/why.md

Namespace folder for GhostDino's static assets, referenced from templates as
`{% static 'home/...' %}` and from CSS as relative `../fonts/...`.

| Folder | Contains |
| --- | --- |
| `css/` | Tailwind source `input.css` and compiled `site.css`. |
| `js/` | `app.js` (site behaviour) and `vendor/` (self-hosted HTMX + Alpine). |
| `fonts/` | Self-hosted woff2 fonts (Latin + Persian: Bricolage Grotesque, DM Sans, Instrument Serif, Vazirmatn, Lalezar) + OFL licenses. |
| `img/` | Optimised GhostDino artwork, emblem, tea and login illustrations, favicons. |

Rebuild styles with `npm run css:build` after changing templates or `input.css`. Never hand-edit
`site.css`.
