# home/static/home/why.md

Namespace folder for GhostDino's static assets, referenced from templates as
`{% static 'home/...' %}` and from CSS as relative `../fonts/...`.

| Folder | Contains |
| --- | --- |
| `css/` | Tailwind source `input.css` and compiled `site.css`. |
| `js/` | `app.js` (site behaviour) and `vendor/` (self-hosted HTMX + Alpine). |
| `fonts/` | Self-hosted Latin woff2 fonts + OFL licenses. |
| `img/` | Optimised GhostDino artwork, emblem, tea illustration, favicons. |

Rebuild styles with `npm run css:build` after changing templates or `input.css`. Never hand-edit
`site.css`.
