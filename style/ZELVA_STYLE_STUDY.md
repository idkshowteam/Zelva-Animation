# Zelva Style Study: v1

The look we are recreating, broken into parts we can test one by one in image generation.
Palette swatches: [`zelva_palette.png`](zelva_palette.png)

## 0. What this is based on

| Source | What we got | Use |
|---|---|---|
| 1 long-form video ("Most Brutal Punishment Rich Lords…", 16:9) | 101 storyboard frames covering the whole video, 160×90 each | scene-level color, lighting moods, composition |
| 12 Shorts (9:16) | ~95–125 storyboard frames each (tiny tiles) | palette per story, lighting variety |
| 5 Shorts with clean 1080×1920 in-video frames | full-res pixels | linework, texture, skin, edges, exact hex |
| 16 cover thumbnails 1280×720 | full-res, but these are covers with title text | secondary reference only (see §1) |

**Caveats**
- Full video files were not reachable: YouTube serves them from googlevideo.com edge hosts, which this environment's network blocks. Everything here comes from storyboards, covers and clean cover frames.
- YouTube compression wipes out fine film grain or paper texture. "No grain" below means there's none at YouTube quality. Test adding a faint grain as a separate step.
- The hex values come from compressed JPEGs, so treat each one as the centre of a range, not an exact pixel.

## 1. Two looks: the in-video look is the target

| | **In-video frames (TARGET)** | Cover thumbnails |
|---|---|---|
| Fills | Flat, cel-like, almost no gradients on characters | More rendered, soft gradients, painterly |
| Light | Read through **color temperature changes of whole flat areas** | Strong glow, bloom, backlight, sparkles |
| Depth | Painted backgrounds, some haze | Heavy depth-of-field blur, cinematic |
| Palette | Muted, chalky, limited | More saturated and contrasty |

The covers are a "hero" upgrade of the same characters. For story frames, aim for the **in-video** look. Keep the cover look as an optional "glow pass" for thumbnails.

## 2. Art style DNA in one sentence

> Flat 2D cel animation with hand-inked, slightly wobbly near-black outlines; caricatured chunky characters with big noses and blush patches; flat matte fills in a limited, chalky palette built on **cobalt/indigo blues against salmon/peach/coral warms**; lighting done by **re-colouring whole shapes** (warm peach in light, blue-violet in shadow) plus hard-edged shadow shapes; lineless gouache-like painted backgrounds with atmospheric haze.

Closest aesthetic families, for vocabulary only: contemporary European indie/editorial animation, Franco-Belgian comic inking, 70s–80s storybook illustration, gouache background painting.

## 3. Color system

### 3.1 Global palette (16-cluster k-means over all frames, by coverage)

| Hex | Role | Share |
|---|---|---|
| `#19171B` | ink / deepest shadow (a warm-violet near-black, never pure black) | 10% |
| `#313654` | indigo shade: the default shadow color | 10% |
| `#636F94` | periwinkle mid / dusk sky | 8% |
| `#494644` | neutral dark (clothing, wood) | 8% |
| `#3B579C` | **cobalt blue**, the signature hue (shirts, skies, night) | 7.5% |
| `#D59180` | **salmon skin / peach light** | 6.5% |
| `#998386` | dusty mauve-grey mid | 6% |
| `#AFB1CD` | lavender haze / pale sky / cool highlight | 6% |
| `#DC8092` | rose pink (skin in warm light, sunset sky) | 6% |
| `#E0C6B1` | cream: effectively the **highlight ceiling** | 5% |
| `#653832` | oxblood / dark warm shadow | 5% |
| `#8C596F` | plum (skin in shade, dusk) | 5% |
| `#CD634B` | terracotta / coral red accent | 5% |
| `#8C724C` | ochre-brown (hair, wood, earth) | 5% |
| `#DBA75A` | mustard gold (crowns, coins, brass, lamplight) | 4% |
| `#557E65` | sage green (rare accent: coats, foliage) | 2% |

**Accent reds** in clean frames are brighter: `#EB4935`, `#F05539`, `#EF4722` (noses, neckerchiefs, flames). Use them sparingly, as the only saturated pop in a frame.

### 3.2 Tone bands: the lighting rule in numbers

| Luminance band | Share of pixels | Mean color | Temperature |
|---|---|---|---|
| Deep shadow (L<20) | 15% | `#1E1B23` | cool (45% cool vs 11% warm) |
| Shadow (L20–40) | 26% | `#4E4458` | **cool blue-violet** (58% cool) |
| Mid (L40–65) | 37% | `#97737B` | neutral mauve |
| Light (L65–80) | 17% | `#D5A49B` | **warm peach** (59% warm) |
| Highlight (L>80) | **only 5%** | `#EBD1BC` | warm cream |

**The core rule: shadows go cool (blue/indigo/violet) and light goes warm (peach/cream).** It holds in every video measured.

Exposure: 5th percentile L≈4–15, mean L≈45, 95th percentile L≈78–85. The frames are **mid-key with compressed highlights**: almost nothing reaches pure white. Brights stop at cream `#EBD1BC`–`#F1CEB1`. Blacks are only in ink lines and silhouettes.

Average chroma is low-to-moderate (≈22–30 in Lab), so the look is **chalky and muted, not neon**. One saturated accent per frame at most.

### 3.3 Lighting moods (palettes measured from long-form scenes)

| Mood | Palette dark → light | Notes |
|---|---|---|
| **Fire night** | `#22191F` `#3D364A` `#635C80` `#7B4346` `#AF605C` `#E88C62` | Indigo night plus orange flame shapes. Characters get warm orange on the fire side and indigo on the other. |
| **Blue dusk** | `#0B0D10` `#342F41` `#384976` `#465D9A` `#9E747A` `#DE9481` | Whole frame sinks into cobalt. Only skin and a few warm accents stay peach. |
| **Peach haze day** | `#1A1614` `#39476A` `#6E474A` `#AE7B75` `#BBA2AF` `#F1CEB1` | Battle/desert: hazy pink-cream air, low contrast backgrounds, figures read as silhouettes. |
| **Interior court** | `#120405` `#531D20` `#32395E` `#6D5957` `#B5784A` `#D1B7C5` | Lavender-pink stone, oxblood velvet, gold trims, light through tall windows. |
| **Clear day** | `#1B150F` `#4C423D` `#797352` `#BA7B6F` `#DA9895` `#E14439` | Olive grass, pink skin, red accent. |
| **Sunset sky** (Shorts) | sky periwinkle `#A4BAE1` → peach `#EEA69E` at the horizon | Flat gradient skies only. |

### 3.4 Skin changes color with the scene light

Characters are not shaded with a fixed skin tone. **The whole skin fill is swapped for the scene's light color**:

| Light | Skin fill |
|---|---|
| Daylight | salmon `#ED8973` / pink `#EF958E` |
| Sunset | soft pink `#E9A29B` |
| Dusk / blue hour | **violet** `#A767A0` |
| Night | **mauve** `#5C3352` |
| Firelight | warm `#AF605C` with an orange edge |

This is the strongest identifying trait and probably the hardest to get from a generator. Test it explicitly (prompt C below).

## 4. Lighting construction

1. **Two-tone cel, at most.** Each shape is a flat lit color plus, at most, one **hard-edged** shadow shape in a cooler, darker hue. No soft airbrushed form-shading on bodies.
2. **Low, raking sun.** Daytime scenes use golden-hour light with **long, hard cast shadows** on the ground and walls.
3. **Rim light.** Backlit or fire-lit characters get a **thin warm orange/peach edge** along the silhouette on the light side, and the rest of the figure stays in the cool shade color. It's a clean edge, not a blurred glow.
4. **Halation / glow.** In-video, glow appears only around **light sources**: flames, sun discs, lanterns, torches. It's soft and small, and never spreads over the whole frame. The covers add much more bloom and sparkle.
5. **Atmosphere.** Haze, smoke and dust are flat, low-contrast layers (lavender-pink in day, indigo in night) that wash out the background and separate it from the inked foreground.
6. **No** volumetric god-rays, lens flares, specular gloss or subsurface skin.

## 5. Linework

- **Color:** near-black (`#0A0A09`–`#1C1A20`). Sometimes dark brown on warm props.
- **Weight:** medium and fairly even, slightly heavier on outer silhouettes. Hand-drawn wobble with **tapered ends**, not vector-perfect.
- **Closed outlines** on characters and foreground props.
- **Interior marks are short flicks and ticks**, not long contour lines:
  - stubble and body hair: scattered small tick marks
  - hair: parallel tick hatching inside a flat hair shape, with a lumpy outline
  - wrinkles, nasolabial lines, eye bags: one or two short strokes
  - freckles and pores: tiny dashes
- **Backgrounds are mostly lineless**: painted shapes, or thin lines tinted toward the background color. This is a key separation device.

## 6. Character design

- **Caricature proportions**: big heads, chunky blocky bodies, huge shoulders on brutes, small kids are round.
- **Noses** are big and often a separate saturated color (red-orange `#F05539` on the cowboy).
- **Eyes** are small. Either dot pupils in white sclera with a heavy upper-lid line, or round blue-grey irises ringed in ink (kids). Expressions come from brow shapes.
- **Blush** comes in two kinds: (a) a soft rounded airbrushed patch, or (b) a **scribbly dry-crayon hatched** red patch. It's the one place where a hand-made texture appears on skin.
- **Hair and mustaches** are big graphic masses: a flat ochre/orange/brown/black fill with ink tick texture.
- **Clothing**: flat fills with a few fold lines, simple pattern shapes (plaid, ermine dots, embroidery as small gold marks). Fabrics read through color, not shading.
- **Metal and brass**: a flat mid tone with one or two hard light shapes. No reflections.

## 7. Backgrounds & environments

- **Painted, gouache-like, lineless**, with simplified geometric architecture: castles as blocks, crowds as repeated simple shapes.
- **Less detail and contrast than the characters.** The far background goes softer and slightly blurred, sinking into haze.
- **Skies are flat** or a simple two-colour gradient (periwinkle into peach). Clouds are simple flat shapes. Night skies are deep navy `#0C182E`–`#131C31`.
- Foliage (palms, trees) is a soft painted mass, sometimes a little out of focus.
- The overall background value usually sits in the mid range, so inked characters pop.

## 8. Texture & "organic" feel

- At YouTube quality, fills are **clean flat digital**: measured grain on flat areas is ≈0.
- The organic feel comes from **hand-made marks**: wobbly line, tick hatching, crayon blush, lumpy silhouettes, slightly imperfect shapes.
- To test: a very faint paper or riso grain over the full frame (an optional finishing step, not baked into prompts at first).

## 9. Composition

- **Shorts (9:16):** a centered character, chest-up or tighter, frontal or three-quarter. Space is kept in the lower middle for yellow subtitle text, so avoid placing key details there.
- **Long-form (16:9):** a mix of wide establishing shots (crowds, burning towns, castles), centered medium shots of rulers or villains, and close-up reaction faces. Frequent symmetrical, stage-like groupings.
- Low camera for powerful characters. Crowds fill the frame edge to edge.

---

## 10. Test plan: step-by-step word testing

Each round changes **one variable** and keeps everything else fixed. Log each result as ✅ works / ❌ wrong / ⚠️ partial, with the words used.

| Round | Variable | Words to test (A vs B) |
|---|---|---|
| 1 | Base medium | "flat 2D cel animation still" vs "flat vector illustration" vs "gouache storybook illustration" |
| 2 | Line | "hand-inked uneven black outlines" vs "thin wobbly ink line, tapered strokes" |
| 3 | Interior marks | "short flicked ink ticks for stubble and hair" vs "sparse hatch marks" |
| 4 | Palette | "muted chalky palette of cobalt blue, salmon pink and cream" vs "limited palette, cool blue shadows and warm peach light" |
| 5 | Lighting rule | "shadows shift to blue violet, light is warm peach" vs "two-tone cel shading with hard-edged cool shadows" |
| 6 | Skin recolour | "skin tinted violet by dusk light" vs "whole figure washed in blue evening light" |
| 7 | Background | "lineless painted background, soft hazy" vs "matte gouache background, atmospheric perspective" |
| 8 | Finish | none vs "faint paper grain" |

**Likely to push away from the style. Put these in the negative / `--no`:** 3D render, Pixar, anime, glossy, soft shading gradients on skin, photorealistic, volumetric light, god rays, lens flare, bloom, heavy film grain, pure white, neon, vector-perfect lines.

**Strongest lever:** a style reference built from the clean Zelva in-video frames (e.g. Midjourney `--sref`) combined with `--style raw` and low stylize. Test this as its own round against text-only prompts.

## 11. First test prompts (round 0 baseline)

Written as single paragraphs with no numbers, per the house prompt format. The hex codes above are for grading and checking outputs, not for the prompts.

**A: Day close-up (Short)**
> Flat 2D cel animation still of a stocky middle-aged rancher with a big round red-orange nose and a thick ginger mustache, framed from the chest up and centered, his head filling the upper half of the frame. Hand-inked uneven black outlines with tapered ends, short flicked ink ticks for stubble, eyebrows and hair strands, flat salmon pink skin with rosy crayon-textured blush on the cheeks, cobalt blue work shirt and coral red neckerchief, all flat matte color with one hard-edged cool shadow tone. Warm low evening sunlight from the left, shadows turn blue violet, highlights stay soft peach cream and nothing is pure white. Lineless painted background of hazy palm trees and a flat sky fading from periwinkle into peach, softer and less detailed than the character. Muted chalky limited palette, European indie animation look. --ar 9:16 --style raw --no 3D, glossy, gradients, anime, photorealistic

**B: Fire night wide (long-form)**
> Flat 2D cel animation still, wide shot of a medieval town burning at night, a hulking bearded executioner standing in the lower right third with his back half turned to us. Deep indigo navy sky, flat black smoke shapes, flat orange and coral flame shapes with a small soft glow around them only, a thin warm orange rim light along the executioner's silhouette on the fire side while the rest of him sits in cool indigo shadow. Hand-inked uneven black outline on the figure only, lineless painted buildings simplified into blocky shapes, flat matte fills, muted limited palette of indigo, plum and ember orange. --ar 16:9 --style raw --no 3D, volumetric light, god rays, lens flare, bloom, photorealistic

**C: Dusk skin-recolour test**
> Flat 2D cel animation still of a small round-faced boy with curly sandy hair and wide blue-grey eyes ringed in black ink, framed from the shoulders up and centered against a flat pink-to-peach sunset sky with a dark blue horizon band behind him. His whole face is a flat violet mauve tone from the dusk light, with soft scribbly red blush patches on the cheeks and nose, a grey linen shirt with a few ink fold lines, hand-inked uneven black outlines and short tick hatching in the hair. Cool light overall with warm sky glow behind, flat matte colors, no shading gradients on skin. --ar 9:16 --style raw --no 3D, glossy, anime, realistic skin

## 12. Open questions for the next round
- Full-resolution long-form frames would sharpen the line and texture findings. Upload a few screen grabs, or open the network to googlevideo.com.
- Do the generations need the yellow subtitle space reserved in Shorts frames?
- Confirm the cover/thumbnail "glow" look is a separate deliverable.
