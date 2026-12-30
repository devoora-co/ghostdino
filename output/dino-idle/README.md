# GhostDino idle animation

13-frame seamless idle loop, 8 fps (1.625 s), 512×512 transparent RGBA frames.

## Deliverables

| File | What it is |
|---|---|
| `frames/frame-00.png` … `frame-12.png` | 13 transparent PNG frames, 512×512 |
| `ghostdino-idle-spritesheet.png` | 3584×1024 transparent RGBA, 7×2 grid of 512×512 cells, row-major (frame index = row × 7 + col), 13 frames |
| `ghostdino-idle-preview.gif` | 512×512, 8 fps looping preview on neutral `#CFD3D8` background |
| `ghostdino-idle.json` | frame count, fps, loop flag, spritesheet layout, per-frame size/position metadata |
| `keyframe-prompts.md`, `prompts/*.txt` | identity lock, topology/prop locks, key-pose and in-between prompts actually used |

## Frame map

| Frame | Source | Beat |
|---|---|---|
| 00 | baseline `sample/dino-standard.png` | neutral start / loop point |
| 01 | in-between sheet A (top-left) | settle start (halfway down) |
| 02 | key pose 02 | settle / squash |
| 03 | in-between sheet A (top-right) | rising |
| 04 | in-between sheet A (bottom-left) | rising |
| 05 | key pose 05 | rise / inhale |
| 06 | in-between sheet A (bottom-right) | settling from tall pose |
| 07 | in-between sheet B (top-left) | settling with sway |
| 08 | key pose 08 | settle / sway |
| 09 | in-between sheet B (top-right) | rebounding |
| 10 | in-between sheet B (bottom-left) | rebounding |
| 11 | key pose 11 | neutral return |
| 12 | in-between sheet B (bottom-right) | near-baseline, closes into frame 00 |

## Pipeline

1. Standardized the shared image to `sample/dino-standard.png` (768×828, subject 300×360).
2. Generated the approved 4-pose key-pose sheet (poses 02, 05, 08, 11) with `google/gemini-nano-banana-3` via the OpenRouter images API; the first attempt was rejected because the glasses shrank to nose-only rings.
3. Generated two 2×2 in-between sheets using the baseline plus key-pose sheet and close-up key-pose cells as references.
4. Matted and despilled the cyan `#00FFFF` background, split the cells, normalized sheet character width to the baseline (uniform scale 0.8122), and placed each frame on a 512×512 canvas with horizontal center x=256 and bottom baseline y=484.

## QA

- 13 RGBA frames at 512×512; 8 fps GIF loops; spritesheet matches frame grid.
- No detached color fragments or stray pixels; single-pixel enclosed alpha hole on frames 02 and 09 (not visible).
- Loop seam 12→00 is near-identical; no redesign, prop swap, or style drift across frames.
- Dark-background and light-background edge checks passed.
