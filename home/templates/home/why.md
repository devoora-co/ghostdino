# home/templates/home/why.md

The single landing page plus its HTMX partials. Everything user-visible on the site is here.

| File | What / why |
| --- | --- |
| `index.html` | The whole page (≈550 lines). Head: inline pre-paint script that applies `localStorage["ghostdino-theme"]` or the OS dark preference as `.dark` on `<html>` before first paint; meta title/description (colon, no em dash), `theme-color`, favicons, OG tags; loads `site.css` and inline SVG sprite (includes `#dino-track` footprint used via `<use>`). Body: fixed `<header>` (skip-ready anchors `#idea`/`#how`/`#practice`, theme toggle, CTA, `Menu/Close` mobile pill with Alpine `x-text`); mobile overlay `<nav>` (footprint trail, links, CTA, quote); `<main>` made `inert` while the menu is open. Sections: hero `#top` (kicker, H1 "Say it out loud. / Dino's got you.", subcopy, CTAs, hero artwork with parallax layers, stamp/bubbles, ribbon, wordmark), `#idea` "What is GhostDino?" (story, "a sample session" chat, how-it-works notes, why card), `#practice` warm-up prompt panel (`.on-night`, HTMX `hx-get="{% url 'home:prompt' %}"` + `hx-target="#prompt-card"` + `hx-swap="innerHTML"`, `hx-disabled-elt`, `#prompt-error` hidden error line, `#prompt-status` live region, includes `partials/prompt_card.html`), and `<footer>` (`.on-night`, final CTA, oversized wordmark). Scripts: `app.js`, then vendored `htmx.min.js` and `alpine.min.js`, all `defer`. Copy is hardcoded English (no i18n tags yet). |
| `partials/prompt_card.html` | Prompt ticket inside the panel: kind badge with `#dino-track` icon, "Prompt N of M", the prompt text, and "Dino's nudge" with the tip. Root has `class="prompt-enter"` (entrance animation) and `data-prompt-id` (used by tests and HTMX exclusion). Styled for the night panel (`text-night` etc.). |
| `partials/theme_toggle.html` | Sun/moon toggle button; expects `classes` variable for position. Uses Alpine `@click="toggleTheme()"`, has static `aria-label`/`title` fallback ("Toggle color theme") plus dynamic text bound to "Switch to light/dark mode"; both SVGs are `aria-hidden`, CSS shows the correct one per theme. |
| `why.md` | This file. |

Folder: `partials/` (fragments for HTMX swaps and template includes).
