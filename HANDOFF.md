# Handoff: Zelva-style swayamvara (fish-eye) scene

Branch: `claude/friendly-brahmagupta-dpf7xu`

## Goal
Generate, in Flow (Nano Banana) through the user's browser, in this order:
1. Character sheets: Drupada, Draupadi, Arjuna, then guards, rival kings, crowd.
2. Asset sheets: bow and arrows, fish target, pool, palace hall, throne dais.
3. Storyboard scenes (`scenes/fish-eye/STORY_FLOW.md`, 9 shots, 9:16).

Compare each result side by side with the Zelva frames, then iterate.

## Setup the new session needs
- Run it on the user's computer (Claude desktop app) with Computer use on.
- Browser: **Chrome with the Claude in Chrome extension**, or the desktop app's built-in browser, logged into Flow. Firefox can only be viewed, not clicked.
- References: the Zelva reference zip (V01–V15, H01–H07, `zelva_palette.png`). The repo has `style/zelva_palette.png` and the pencil sketch `style/sketches/sketch_01_face_studies.jpg`.

## Decisions (from the user)
- **Do not use the old round-2 king image (Drupada A) as a reference.** It is too detailed, organic and realistic.
- Shapes come from the user's sketch: Arjuna = the slim muscular man with wavy hair, Drupada = the fat trapezium face with the big mustache, Draupadi = the round face. The big-headed man with glasses is not used.
- Skin: Indian browns, not dark and not tan. The Zelva look is rosy brick browns.
- Colour: follow the palette hex codes. Muted, chalky, mid-luminance. Not saturated, not pale.
- Get the look **in the generation**. The colour grading script is only for measuring.

## Where things are
- `style/ZELVA_COMPARISON.md`: measured gaps between our outputs and Zelva, plus the v3 prompt rules. Read this first.
- `style/CHARACTER_DESIGN.md`: shape language, the cast read frame by frame, the sketch mapping.
- `scenes/fish-eye/CHARACTER_SHEETS.md`: shape plan and the v2 prompt bodies for all 11 sheets. Rewrite the style part with the v3 rules.
- `scenes/fish-eye/PROMPTS_V3.md`: the v3 prompts for Drupada, Draupadi, Arjuna and the turnaround. They follow the rules in `ZELVA_COMPARISON.md`: attach the palette image, hex colours, cool indigo/plum shadows, thick `#19171B` brush ink, grain and dust specks, gouache blotching, a halation backlight, a blurred dusky periwinkle backdrop, and no vector look, offset outline shadows or plain grey background.
- `tools/zelva_grade.py`: measuring and fallback grade (`python3 tools/zelva_grade.py IMG -o OUT`).

## Status
The step-A outputs had good shapes but the wrong look: pale and candy colours, tan skin, warm shadows, thin vector lines, no texture, no light. Next step: run the v3 prompts in Flow, compare against Zelva, and iterate until the look locks. Then do the turnarounds, the remaining sheets and the scenes.
