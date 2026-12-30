# GhostDino idle — keyframe prompts

Model: `google/gemini-nano-banana-3` via OpenRouter (`POST /api/v1/images`), baseline reference `sample/dino-standard.png` (768×828, subject 300×360, chroma key `#00FFFF`).

## Identity lock

- Subject: GhostDino — chubby ghost-dinosaur mascot floating in mid-air (no feet/legs), front three-quarter view facing slightly screen-right, soft storybook watercolor/gouache children's-book illustration, hand-painted paper texture, thin warm-brown outlines.
- Body: cream-white plush body, large round head blending into a pear-shaped body; lower body flows into a wispy curled ghost tail toward screen-left/bottom with soft spiral curls.
- Head: two small rounded tan horns on top; row of green pod/leaf-shaped dorsal spikes down the screen-left edge of the head/back to the tail; large round purple eyes with white highlights; **large thin round red wire eyeglasses — each circular rim completely surrounds one whole purple eye, small red bridge over the nose, clear lenses (never shrink to tiny nose-only rings)**; rosy pink cheek blush; open happy smiling mouth with dark-red interior and pink tongue.
- Neck: coral-red bow tie.
- Arms: two short stubby cream-white arms with mitten hands.
- Props: screen-left hand holds a small wooden-framed black chalkboard (dark charcoal slate, small white chalk stick); screen-right hand holds a slim brown wooden pointer stick angled up toward screen-right with a round knob tip.
- Inventory: exactly 2 horns, 2 eyes, 1 pair of large round red glasses, 2 arms, 1 bow tie, 1 vertical wooden-framed chalkboard, 1 chalk, 1 pointer, same green dorsal pods (≈11), same ghost tail curl. No redesign, simplification, new details, proportion/palette/outline/style changes.
- Palette: cream `#F7F1E6`, green pods `#8FBF4A`/`#5E8F32`, tan horns `#CBA57E`, purple eyes `#5A3EC0`, red glasses/bow `#D9433E`, pink cheeks `#F0A0A0`, wood `#8B5A2B`, slate `#3E3B3A`.

## Topology / prop locks (screen space)

- `coordinateSpace: screen-space`
- `activeLimb: whole-body vertical breathing (head + torso)`; no limb attacks.
- `propHand` screen-left: chalkboard + chalk; screen-right: pointer. Hands never swap; arms stay attached to their original shoulders.
- `passiveAccessory`: green dorsal pods and horns follow the head/back surface; tail root stays attached to the lower body and never detaches.
- `anchorSurface`: bottom of the ghost tail curl; same vertical baseline and same center in every cell.
- Chroma key: `#00FFFF` (pure cyan absent from the character palette); flat opaque, no shadows/effects.

## Poses (indices 02 / 05 / 08 / 11)

### 02 — settle (down beat)
Idle settle beat. Whole body gently compresses about 5% vertically and lowers slightly; head dips a touch; shoulders and arms relax; chalkboard and pointer sink with the body; ghost tail curl tightens and droops slightly. Eyes stay open, happy mouth unchanged. Same horizontal center and bottom baseline.

### 05 — rise (inhale beat)
Idle rise beat. Body gently stretches about 5% taller and lifts slightly; head lifts, shoulders rise; pointer hand raises the pointer a touch; ghost tail extends and lifts slightly. Eyes open, happy mouth unchanged. Same center and bottom baseline.

### 08 — settle (sway beat)
Idle settle beat with a very slight sway toward screen-right. Body sinks softly again; head tilts a touch; pointer dips gently; chalkboard stays in front of belly; ghost tail curl shifts slightly with the sway. Eyes open, happy mouth unchanged. Same center and bottom baseline.

### 11 — neutral return
Almost the baseline neutral pose: tiny upward rebound toward the original pose before looping to frame 13 (the baseline). All props near baseline positions, gentle settle of the dorsal pods and tail. Eyes open, happy mouth unchanged. Same center and bottom baseline.

## Sheet constraints

- Key-pose sheet: one square image, 2×2 grid = four separate full-body sprites, read left-to-right then top-to-bottom.
- Large flat pure cyan `#00FFFF` gutters; no shadows, floor, glow, effects, text, labels, borders, grid lines, frames, watermarks.
- Every sprite complete in its own cell, centered, identical apparent scale, same bottom baseline and center.
- Identity-alignment rules in every prompt: use the provided baseline image as the exact visual identity source, not loose inspiration; preserve silhouette language, body-part count, face/eyes, markings, prop size, palette, outline weight and style; only change pose and timing; do not redesign, simplify, beautify, add/remove details, change proportions, or reinterpret the character.
- In-between sheets: 2×2 grid, four chronological cells, reference baseline + approved key-pose sheet + adjacent anchors, repeat side/prop locks, same cyan key, same gutters, same scale/baseline.
