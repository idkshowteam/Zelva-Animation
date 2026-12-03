# Round 2: fixing what round 1 missed (Nano Banana in Flow)

## Round 1 measured against Zelva

| | Gen A | Gen B | Zelva frames | Gap |
|---|---|---|---|---|
| Shadow color | `#5E2B30` maroon (warm) | `#5E222B` maroon (warm) | `#322937` indigo-violet (cool) | **Biggest miss: shadows must be cool** |
| Blue/cool share of frame | 0% | 0% | ~20–33% | No blue counterweight at all |
| Red-hue share | 75% | 62% | ~25% | Monochrome red |
| Average chroma | 34 | 38 | ~26 | Too saturated, not chalky |
| Texture noise on flat areas | 0.15 | 0.33 | 0.06–0.12 | Paper/brush grain where Zelva is clean |
| Brightest areas (L p95) | 67 | 81 | ~80 | Gen A has no bright light source, so no halation |

What I see:
- **Face:** pretty, symmetrical "editorial illustration" face. Zelva faces are designed as characters: one big flat facial plane, small features set a little low, the nose as one long ink line with a hooked nostril, heavy lid strokes, thick tapered brows, flat blush patches (not circles), tiny ink dashes for pores, slight asymmetry.
- **Line:** sketchy multi-stroke pencil lines. Zelva uses one clean confident ink line.
- **Texture:** grain lives in the fills. Zelva keeps fills clean; texture is only drawn ink marks (dashes, ticks, scribbled blush).
- **Background:** flat pastel wash. Zelva backgrounds are soft-focus, light-rich and atmospheric (haze, light shafts, bloom, depth blur), more "cinematic" than the flat characters. That contrast is a large part of the organic feel.
- **Halation:** none. In film, bright light scatters through the emulsion and bounces off the film base, leaving a warm red-orange glow bleeding past the edges of bright areas. In Zelva frames (H03, V09, V12, V11) a bright window, sky or lamp behind the character bleeds a soft warm glow over the silhouette edges, while the ink line stays sharp.

## Changes in round 2
1. Say "frame from a 2D animated film" instead of "illustration" (which pulls toward editorial/Procreate art).
2. Spell out the face design.
3. Force cool violet shadows and a slate/cobalt counterweight.
4. Ban grain and sketch lines in fills.
5. Always put a bright light source behind the subject, to get halation.
6. Describe the background as soft-focus, atmospheric and richer in light than the character.

## Reference images to attach in Flow (from the reference pack)
| Shot | Attach |
|---|---|
| Draupadi | V01 (face design), H03 (halation/backlight), V11 (interior light) |
| Drupada | H03, H02 (royal caricature), V08 (elder) |
| Hall wide | V11, V12, H04 |
| Arjuna | V01, V02 (cool skin, warm rim), V14 (water) |

The prompts are in the session reply. Log the results below.

## Log
| Shot | Gen | Shadows cool? | Blue present? | Face Zelva-like? | Halation? | BG soft and atmospheric? | Notes |
|---|---|---|---|---|---|---|---|
| F01 Draupadi | R1 A | ❌ | ❌ | ❌ pretty | ❌ | ⚠️ flat | strong red mono |
| F01 Draupadi | R1 B | ❌ | ❌ | ❌ pretty | ❌ | ⚠️ pastel | storybook, grain |
