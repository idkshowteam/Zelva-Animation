# Our Flow outputs vs Zelva: measured side by side

Compared: 13 Zelva frames (V01, V03–V06, V08–V12, H01–H03) against the step-A character outputs (Drupada, Draupadi, Arjuna) and two round-3 close-ups. All images were resized to the same long side before measuring. Script: `tools/zelva_grade.py`. The comparison image is `comparison_grade_v1.jpg`.

| Measure | Zelva median | Ours (step A) | What it means |
|---|---|---|---|
| Mean lightness (L) | 59 | 69–76 | ours are washed out and too bright overall |
| Mean chroma | 30, inside the palette's muted range | 12–20, but with bright candy accents (saree, gold, orange cloth) | ours are both **faded and harshly saturated in spots**. Zelva colours are consistently muted, mid-luminance and chalky (see `zelva_palette.png`) |
| Skin hue | rosy / salmon / brick-red: a > b (e.g. `#EB8382`, `#9E514A`, `#A25B72`) | tan / caramel / orange: b > a (`#C17657`, `#BA7D54`, `#DD956E`) | our skins read beige-orange. Zelva browns are **rosy brick browns** |
| Shadow colour (b) | +1.5: neutral to cool, indigo / plum | +14 to +24: warm brown | our shadows have no cool fill light |
| Cool-colour share of frame | 14% | ~0% | no cobalt / periwinkle counterweight at all |
| Eye whites / lightest neutrals | lavender-grey `#B5BDD2`, cream `#EBD1BC` | near white | Zelva has nothing pure white |
| Ink | warm near-black, thick brush line, varied weight | thin, uniform, vector-like, plus a **lavender offset shadow along every contour** | the offset outline shadow never appears in Zelva |
| Fine texture in flat areas | ~2× ours | very clean digital fills | Zelva has film grain, dust specks, soft gouache blotching, ink dashes for pores, crayon blush |
| Small ink marks per megapixel | 145 | 47–207 | Zelva uses many small ticks: pores, stubble, beard and brow ticks |
| Background / light | always a lit environment: backlight halation, haze, bloom, vignette | flat light-grey paper | removing the environment removed the lighting and organic feel |

## Rules for prompts (v3)
1. Name the palette and attach `zelva_palette.png`. Ask for **muted, chalky, mid-luminance** colour, never bright or candy.
2. Skins: rosy brick browns, not tan or beige.
3. Shadows: indigo `#313654`, plum `#8C596F`, violet-grey `#4E4458`. Never brown or black.
4. Thick hand-inked brush outline in `#19171B`, varied weight. Ban "thin uniform vector lines" and "coloured offset outline shadows".
5. Spell out the texture: grain, dust specks, gouache blotching, pore dashes, crayon blush, hair as a black mass with pale blue strand strokes, beards and brows as ink ticks.
6. Never use a plain light-grey background. Use a softly blurred dusky periwinkle / lavender backdrop with a warm glow behind the character. That gives the halation rim and the cool counterweight.
7. Zelva faces, not doll faces: heavy lids, dot pupils, the nose as the anchor, a small low mouth, flat blush patches.

## The grade script
`tools/zelva_grade.py` pulls any frame toward the palette: hue toward rosy skins, a soft nearest-swatch palette pull, cool shadows, warm violet ink, lavender whites, grain, specks, halation and vignette. It is a **measurement and fallback tool**. The target is to get this look straight out of the generator.
