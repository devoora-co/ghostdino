# home/static/home/js/vendor/why.md

Self-hosted third-party scripts so the page works offline and without a CDN.

| File | What / why |
| --- | --- |
| `htmx.min.js` | HTMX 2.0.7 minified. Drives `hx-get`/`hx-target`/`hx-swap`/`hx-disabled-elt` on the prompt "Deal me another" button. |
| `alpine.min.js` | Alpine.js 3.15.0 minified. Drives the `site` component: theme toggle, mobile menu (`x-show`, `x-text`, `x-bind`), `x-effect` inert toggles. |
| `why.md` | This file. |

Loaded by `index.html` after `app.js`, all with `defer`. Do not modify these files; replace with a
new upstream build if upgrading.
