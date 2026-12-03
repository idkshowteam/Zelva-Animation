# Round 2 review and plan for round 3

## Round 2 measured
| Output | Shadow (b*, neg = cool) | Blue share | Chroma | Hue variety | Line density | Grain |
|---|---|---|---|---|---|---|
| Drupada A ★ | −8 ✅ | 36% | 22 | 2.38 | 18% ❌ | 0.14 |
| Drupada B | −11 ✅ | 48% ❌ | 20 | 1.56 ❌ | 19% ❌ | 0.20 |
| Drupada C | −8 ✅ | 36% | 16 ❌ | 2.26 | 26% ❌ | 0.46 ❌ |
| Hall | −15 ✅ | 57% ❌ | 21 | 2.31 | 11% | 0.18 |
| Arjuna | −6 ✅ | 40% | 15 ❌ | 2.41 | 11% | 0.15 |
| Draupadi | +0.5 | 26% | 26 | 2.33 | 14% | 0.28 |
| **Zelva frames** | **−7** | **33% (faces 15%)** | **27–30** | **2.6–2.7** | **~10%** | **0.07–0.12** |

## Diagnosis
1. **Fixed:** shadows are now cool violet instead of maroon.
2. **Overcorrected:** the frames sank into a grey-purple wash: too much blue, too little chroma, too few distinct hues. Zelva is muted but built from **bold, clearly different local colours** (cobalt shirt, orange vest, red scarf, gold, sage). The light shifts the temperature on top of those colours; it doesn't replace them.
3. **Too many lines.** Line density is double Zelva's: comic-book hatching and wrinkle lines everywhere. Zelva uses **big simple shapes, few interior lines, large flat areas**, and keeps fine texture for the edges of hair and beards, pores and blush.
4. **Character design is generic.** Zelva shape language: a strong head shape (block, long oval, round), exaggerated features (huge nose, tiny dot eyes in white, heavy lids), almost no modelling on the face.
5. **"Violet shadow" was taken literally** (Draupadi's face split down the middle). Zelva faces are mostly one flat skin tone. Shadows are small shapes under the hair, brow, nose and chin.
6. **Lighting is one-directional.** The fix is three-point lighting in Zelva terms:
   - **Key:** warm gold from the window or fire
   - **Fill:** cool blue violet. This is what sets the shadow colour and keeps it from going black.
   - **Back:** warm, with halation bleeding over the silhouette edge while the ink stays sharp
   - Plus practical lights (lamps) with a small bloom.
7. **Wide shot logic.** The king sits center on the throne, Draupadi stands beside him with the garland, and guards stand behind them, simple and slightly blurred. Guests are static simple shapes along the sides, which pulls focus to the dais. The scale of the room comes from the dais and windows.

## Pipeline from here
1. **Style anchor.** Image-guided restyle: attach one Zelva frame plus our best output and ask Nano Banana to redraw ours in that frame's style. Test whether image guidance beats text.
2. **Environment plates.** Empty hall master plate (lighting locked: window side, time of day, colours), then a dais close plate, the pool and the ceiling wheel.
3. **Character sheets.** Drupada (from Drupada A's face), Draupadi, Arjuna, guard. Front, three-quarter and profile views, expressions and colour swatches.
4. **Scenes.** Compose each from its character sheet, environment plate and Zelva refs, following the storyboard framing and the three-point light recipe.
