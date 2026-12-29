# GhostDino Design System

Reading this as: hand-made storybook-print landing page for English learners, in a warm paper + ink + chartreuse + coral visual language, dial ENERGY 6/10, RHYTHM 5/10, MOTION 5/10.

Measured from the running home page at `http://127.0.0.1:8123/` in Chromium (viewport 1520x848, full page 4224px; also checked at 390x844 and 320–1920 for overflow). Every value below comes from computed styles, source tokens in `home/static/home/css/input.css`, or `contrast-check.py`. Raw captures stay in `.antislop-pixel/`.

## Tokens

Three scopes: light (`:root`), `.dark`, and `.on-night` (prompt panel + footer, stay night-coloured in both themes).

| Token | Light | Dark | On-night |
|---|---|---|---|
| `--bg` | `#f4eedf` | `#0f0d20` | `#14112c` |
| `--surface` | `#ece3d0` | `#141128` | `#1a1635` |
| `--card` | `#fbf7ed` | `#1c1838` | `#1d183b` |
| `--ink` | `#1d1a3a` | `#f6efdf` | `#f6efdf` |
| `--ink-2` | `#5c5777` | `#a9a3c2` | `#b4aecb` |
| `--line` | `rgba(29,26,58,.14)` | `rgba(246,239,223,.14)` | `rgba(246,239,223,.16)` |
| `--line-strong` | `rgba(29,26,58,.3)` | `rgba(246,239,223,.32)` | `rgba(246,239,223,.36)` |
| `--coral-ink` | `#a63b1f` | `#ff9c82` | `#ff9c82` |
| `--brand-lime` | `#c7d93f` | same | same |
| `--brand-coral` | `#ff8667` | same | same |
| `--brand-night` | `#14112c` | same | same |
| `--brand-cream` | `#f7f0df` | same | same |

Translucent fills: micro tags use 55% `--card`, header/theme buttons use 70% `--card`, tape uses 84% `--brand-lime`.

## Contrast (checked, not eyeballed)

Normal text threshold 4.5:1, large text 3:1.

| Pair | Ratio | Result |
|---|---|---|
| ink / bg (light) | 14.39 | PASS |
| ink-2 / bg · surface · card (light) | 5.88 · 5.34 · 6.36 | PASS |
| coral-ink / bg · surface · card · cream (light) | 5.55 · 5.04 · 6.01 · 5.66 | PASS (clears 5:1 everywhere) |
| ink / bg (dark) | 16.68 | PASS |
| ink-2 / bg · surface · card (dark) | 7.92 · 7.63 · 7.04 | PASS |
| coral-ink / bg · surface · card (dark) | 9.40 · 9.06 · 8.35 | PASS |
| ink / on-night | 15.99 | PASS |
| ink-2 / on-night bg · surface · card | 8.60 · 8.15 · 7.91 | PASS |
| coral-ink / on-night bg | 9.01 | PASS |
| night / lime · coral | 11.71 · 7.73 | PASS |
| ink / lime | 10.65 | PASS |
| cream / night | 16.13 | PASS |
| night/65 / cream | 5.44 | PASS |
| night/80 / cream | 7.61 | PASS |

Known non-text decoration: lime footprints at coral/45–55 are `aria-hidden` and fail 3:1; they carry no meaning.

Focus indicator: `2px solid var(--coral-ink)` with `3px` offset, 3:1+ against every background. Decorative hairlines use `--line`; component boundaries are 2px `--ink` (or `--brand-night`/`--ink` in night islands), well above 3:1.

## Typography

Self-hosted woff2 only (`home/static/home/fonts/`, OFL license files alongside):

| Role | Family | Weight | Style |
|---|---|---|---|
| Display / headings / buttons / nav | Bricolage Grotesque | 400–800 | normal |
| Body | DM Sans | 400–700 | normal |
| Kicker / editorial accent | Instrument Serif | 400 | italic (regular also loaded) |
| Persian body / UI (`:lang(fa)`) | Vazirmatn | 100–900 | normal |
| Persian display / headings (`:lang(fa)`) | Lalezar | 400 | normal |

Persian (`/fa/`, `dir="rtl"`) swaps `--font-sans` to Vazirmatn and `--font-display` / `--font-serif`
to Lalezar + Vazirmatn, zeroes letter-spacing (`:where(body *):lang(fa)`), keeps the serif roles at
weight 600, and raises heading line-height to `1.35` (up from ~0.9–0.95). The `:lang(fa)` rules are
element-scoped, so English islands (`lang="en"`) inside the Persian page keep Bricolage / DM Sans. Route under
`LocaleMiddleware`; `/` redirects to `/en/` or `/fa/`, and the header switches between them.

Measured scale (desktop → 390px):

| Role | Size / line-height | Weight | Tracking |
|---|---|---|---|
| H1 hero | 85.6 / 77.04 (ratio 0.9) → 43.68 / 39.312 | 800 | −3.852px (−0.045em) |
| H2 section | 74.4 / 70.68 | 700 | −2.976px (−0.04em) |
| H4 | 23.2 / 34.8 | 700 | −0.464px (−0.02em) |
| Kicker | 21.6 / 24.84 | 400 italic | 0 |
| Lead paragraph | 18.4 / 31.648 | 400 | 0 |
| Body | 15.2 / 24.7 | 400 | 0 |
| Large body | 16.32 / 27.744 | 400 | 0 |
| Nav link | 15.2 / 22.8 | 600 | 0 |
| Micro tag | 12.48 / 14.976 | 500 | 0 |
| Wordmark footer | 310.08 / 266.67 | 800 | −18.605px (−0.06em) |

Line-height ratios: headings ~0.9–0.95, body ~1.55–1.7. Letter-spacing is negative on display sizes only; body and small text stay `normal`.

## Layout

- Container `.wrap`: `max-width: 1248px`, horizontal padding `40px` (20px below 640px, 32px from 640px), centered.
- Direction: every layout property uses logical sides (`start`/`end`, `inset-inline`, `margin-inline`, `padding-inline`, `border-end-*`), so the whole page mirrors under `dir="rtl"`. `[dir="rtl"]` flips the nav underline origin, the marker-swipe origin, and the `.arrow-slide` offset/scale. Intentionally English content (prompt text, tips, sample chat, stamp, wordmark) is pinned with `lang="en" dir="ltr"`.
- Header: flex, `justify-content: space-between`, height `84px` desktop / `76px` at 390px; fixed, transparent at top, then `bg-bg/95` with backdrop blur and a bottom border once scrolled or the menu is open.
- Horizontal overflow: 0px at 320, 360, 390, 640, 768, 1024, 1280, 1920.
- Tap targets: every visible `a`/`button` ≥ 44×44 at 390px (measured; none below).
- Breakpoints in source: `sm` / `md` / `lg` (Tailwind defaults); the hero splits into a 7/5 copy-art column grid at `lg`.

## Radii

| Use | Value |
|---|---|
| Cards, image frames | `28px` (1.75rem) |
| Prompt panel | `32px` (2rem) |
| Prompt card | `22.4px` (1.4rem) |
| Chat bubble | `20px 20px 20px 6px` (tail on the last corner) |
| Bubble (tail corner) | `18.4px 18.4px 18.4px 4.8px` |
| Buttons, pills, motif | `999px` |
| Hero arch frame | outer `999px 999px 40px 40px`, inner image `999px 999px 32px 32px` |

## Elevation (hard offset, no blur)

| Element | Shadow |
|---|---|
| Chat card | `8px 8px 0 var(--brand-lime)` |
| Why card image | `8px 8px 0 var(--ink)` |
| Prompt panel | `8px 8px 0 var(--brand-coral)` |
| Prompt card | `6px 6px 0 var(--brand-lime)` |
| Sticker bubble | `4px 4px 0 var(--brand-night)` (dark mode: `rgba(247,240,223,.22)`) |
| Button | `4px 4px 0 var(--ink)` resting, `6px` hover, `2px` active; `.btn-sm` rests at `3px` |
| Small callout | `2px 2px 0 var(--ink)` |

## Components

- **Button** (`.btn-primary`, `.btn-ghost`, `.btn-sm`): pill, `2px solid var(--ink)`, Bricolage 700 14.72px, `min-height: 44px`, padding `10.88px 17.6px`, gap `9.6px`, offset shadow. Primary fill is lime; hover nudges the button −2px/−2px and grows the shadow to 4px; active presses it +2px/+2px. Arrow icon nudges on hover in the flow direction.
- **Nav link**: 15.2/600, `min-height: 44px`, resting opacity .82, hover opacity 1 with a 2px coral-ink underline scaling in from the start edge.
- **Theme toggle**: 44px circular button, 1px `--line` border, 70%-alpha card fill, 44px hit area, icon swaps sun/moon; transitions 0.25s.
- **Bubble / sticker**: Bricolage 700, 15.2px, 2px night border, tail-off radius, hard 4px shadow; hero stickers rotate −3° and +2°, `bubblePop` entrance.
- **Micro tag**: pill, 12.48/500, 1px `--line`, `--ink-2` text, padding `6.4px 12.8px`.
- **Chat card**: 28px radius, 2px ink border, 8px lime shadow, `--card` fill; alternating bubbles, avatar, typing region. Reduced opacity during HTMX swap.
- **Prompt card** (`#prompt-card`): `min-height: 308px` (prevents layout jump on swap), cream fill, 22.4px radius, 6px lime shadow, padding 24px (32px from 640px); kind badge with footprint, "Prompt N of M", prompt text, and a dashed-divider "Dino’s nudge" row. Excludes the currently shown prompt via `?not=<id>` so every deal is a new one.
- **Prompt panel**: night island (`.on-night`), 32px radius, 2px cream border, 8px coral shadow, padding 24px to 48px across breakpoints; contains the card and the "Deal me another" button.
- **Login form**: `.field-input` (min-height 48px, 2px ink border, 16px radius, card fill on hover/focus, lime focus glow plus the shared coral `:focus-visible` outline, coral border on `aria-invalid="true"`), `.password-toggle` (text button inside the field at inline-end, 44px hit area, `--ink-2` → ink on lime hover), `.login-alert` (2px coral-ink border and text on a 12% coral-tinted card, `role="alert"`), `.login-title` (display heading; serif italic coral `em` in English, display font in Persian).
- **Kicker**: Instrument Serif italic, `--coral-ink`; identity motif is the `#dino-track` footprint (ribbon, badges, footer, stamp) plus the serif italic voice.
- **Hero character**: inline SVG explorer Dino (`.hero-character`) flies in from outside the viewport (`translate(112vw, 18vh) rotate(10deg)` → settled, RTL mirrored to the start side), 1.3s `cubic-bezier(0.22,1,0.36,1)` delay 0.15s; sits on the lime disc with stamp, bubbles and gentle scroll parallax (`[data-parallax]`). Pupils track the pointer (clamped per eye), he smiles and blinks on hover (off under reduced motion). The arch frame (`999px 999px 40px 40px`, inner `32px`, `archIn`) remains on the login page.
- **Section reveal**: `[data-reveal]` moves from opacity 0 / translateY(24px) to visible when the IntersectionObserver fires; 0.85s `cubic-bezier(0.22,1,0.36,1)`.

## States & Motion

All animations run once, no infinite loops. Reduced motion collapses durations to `1e-06s` (measured via `prefers-reduced-motion: reduce`).

| Motion | Duration | Delay | Easing |
|---|---|---|---|
| heroLine (H1 lines) | 1.05s | 0s | `cubic-bezier(0.22,1,0.36,1)` |
| heroRise (copy) | 0.85s | 0.1s | same |
| heroArrive (hero character) | 1.3s | 0.15s | `cubic-bezier(0.22,1,0.36,1)` |
| archIn (login image) | 1.05s | 0.2s | same |
| bubblePop (hero stickers) | 0.65s | 0.45s | `cubic-bezier(0.34,1.56,0.64,1)` |
| swipeIn (marker underline) | 0.85s | 0.7s | `cubic-bezier(0.22,1,0.36,1)` |
| promptIn (new prompt) | 0.45s | 0s | same |
| Scroll reveal | 0.85s | none | same; 0.55s chat bubble stagger (80/380/700ms delays) |
| Button transitions | 0.22s | none | spring for transform/shadow, ease for colors |
| Theme toggle | 0.25s | none | ease |
| Prompt loading state | HTMX request | none | button opacity .62 + disabled, spinner visible, card dims to .65 |
| Prompt error state | until retry | none | inline error line, the same deal button is the retry, no layout shift |

## Copy rules baked in

- No em dashes anywhere; use commas, colons, full stops. Curly apostrophes (’).
- No uppercase-tracked eyebrows; kickers are serif italic sentence case.
- Honest placeholder: the prompt booth is labeled as a preview, not a finished product.
- Sentence-case buttons with a verb ("Start with a warm-up", "Try a warm-up", "Deal another prompt").
- Meta title/OG use a colon instead of an em dash: "GhostDino: Say it out loud. Dino’s got you."

## Accessibility baseline

- Skip link first in tab order, jumps to `#main`.
- Single H1; landmarks header/nav/main/footer; the brand links point back to `#top`.
- Theme toggle has a static `aria-label`/`title` fallback ("Toggle color theme") plus dynamic text bound to the current state; the sun/moon icon swap is driven by CSS.
- Mobile menu: button `aria-expanded`/`aria-controls`, Escape closes, scroll lock + `inert` on main while open, focus returns to trigger.
- Prompt rail: `aria-live="polite"` status ("Dealing a new prompt."), focus retained on the deal button across HTMX swaps, error has a working retry.
- All interactive states have visible non-color indicators (underline, press transform, icon swap, text status).
- Contrast verified with `contrast-check.py`; both light and dark themes checked.
- Language switcher is a real `<a>` in the header with `hreflang`, `lang`, and a translated `aria-label`; the other language's page is a full navigation.
- Persian text uses the same token contrast pairs; `:lang(fa)` typography changes only family, tracking, and heading line-height. No horizontal overflow at 320–1920 in either language.
