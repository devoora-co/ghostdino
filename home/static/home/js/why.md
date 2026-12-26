# home/static/home/js/why.md

Client-side behaviour. Everything is vanilla JS + Alpine.js; HTMX handles the prompt fetch.

| File | What / why |
| --- | --- |
| `app.js` | Loaded with `defer` before the vendor scripts. (1) Registers Alpine component `site`: state `dark` (read from `<html>.dark`), `menuOpen`, `scrolled` (scrollY > 16); `init` binds a passive scroll listener, syncs `<meta name="theme-color">`, and toggles `html.overflow-hidden` with `menuOpen`; `toggleTheme` flips `.dark`, adds `.theme-anim` for 420ms, persists `localStorage["ghostdino-theme"]` (swallows private-mode errors), updates theme-color; `destroy` removes listeners. (2) Prompt widget feedback: while `#prompt-error` exists, listens to HTMX events on `body` for `#prompt-deal`: hides the error and sets `#prompt-status` to the translated `document.body.dataset.msgDealing` string (the template's `data-msg-dealing`, empty string fallback), not a hardcoded English string; shows the error and clears status on `responseError`/`sendError`/`timeout`; on `afterRequest` shows error if failed, else clears status, then restores keyboard focus to the button if it fell back to `body` (because `hx-disabled-elt` disables it). (3) Scroll reveals: `[data-reveal]` elements get `.is-visible` via `IntersectionObserver` (threshold 0.12), or immediately if unsupported/reduced-motion; disconnects when reduced motion turns on. (4) Parallax: `[data-parallax]` translates by `scrollY * speed` within nearest `[data-parallax-scope]`; `[data-parallax-rel]` translates relative to the scope's vertical midpoint; rAF-throttled, skips off-screen scopes, clears transforms when reduced motion is on. (5) Password toggle: reveals each `[data-password-toggle]` button (the button ships with `hidden` so it only appears when JS runs), toggles its target input between `password` and `text`, swaps the visible label and `aria-label` from the button's `data-show-*`/`data-hide-*` attributes, updates `aria-pressed`, and returns focus to the input. |
| `vendor/htmx.min.js` | Upstream HTMX 2.0.7, self-hosted minified. Do not edit. |
| `vendor/alpine.min.js` | Upstream Alpine.js 3.15.0, self-hosted minified. Must load before Alpine initialises but after `app.js` registers the `alpine:init` listener (all scripts are `defer`, order preserved). Do not edit. |
| `why.md` | This file. |

Folder: `vendor/` (third-party libraries).
