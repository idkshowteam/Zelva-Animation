"""Zelva grade: push a generated frame's pixels toward the measured Zelva look.

What it fixes (measured in style/ZELVA_COMPARISON.md):
  - pale, faded colour        -> chroma boost, darker mid-tones
  - tan / orange skin         -> hue rotated toward Zelva's rosy brick-red skins
  - warm brown shadows        -> shadows pushed toward cool plum / indigo
  - pure black ink            -> warm violet near-black ink
  - white eye whites, papers  -> tinted lavender / cream, nothing pure white
  - dead-flat digital fills   -> fine film grain, soft paper mottling, sparse dust specks
  - no light                  -> warm halation glow around bright areas, soft vignette

It cannot fix shapes, line quality or composition: those come from the prompt.

Usage:
  python3 tools/zelva_grade.py IN [IN ...] -o OUT_DIR [--strength 1.0] [--seed 1]
"""
import argparse
import os

import numpy as np
from PIL import Image
from skimage import color
from scipy.ndimage import gaussian_filter


def smooth(x, lo, hi):
    t = np.clip((x - lo) / (hi - lo), 0, 1)
    return t * t * (3 - 2 * t)


PALETTE_HEX = [
    # core
    '19171B', '313654', '3B579C', '636F94', 'AFB1CD', '557E65',
    # warm side
    'E0C6B1', 'D59180', 'DC8092', 'CD634B', 'DBA75A', '653832',
    # tone bands
    '1E1B23', '4E4458', '97737B', 'D5A49B', 'EBD1BC', '8C596F',
    # fire night
    '22191F', '3D364A', '635C80', '7B4346', 'AF605C', 'E88C62',
    # blue dusk
    '0B0D10', '342F41', '384976', '465D9A', '9E747A', 'DE9481',
    # peach haze day
    '1A1614', '39476A', '6E474A', 'AE7B75', 'BBA2AF', 'F1CEB1',
    # skin by light
    'ED8973', 'EF958E', 'E9A29B', 'A767A0', '5C3352', 'AF605C',
]
PALETTE_LAB = color.rgb2lab(
    np.array([[int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)] for h in PALETTE_HEX])[None])[0]


def palette_pull(L, a, b, s, ink, temp=9.0, k_ab=0.7, k_L=0.25):
    h, w = L.shape
    X = np.dstack([L, a, b]).reshape(-1, 3)
    P = PALETTE_LAB
    out = np.empty_like(X)
    for i in range(0, len(X), 200_000):
        x = X[i:i + 200_000]
        d2 = (0.35 * (x[:, None, 0] - P[None, :, 0])) ** 2 + \
             (x[:, None, 1] - P[None, :, 1]) ** 2 + (x[:, None, 2] - P[None, :, 2]) ** 2
        wts = np.exp(-(d2 - d2.min(1, keepdims=True)) / (2 * temp ** 2))
        wts /= wts.sum(1, keepdims=True)
        out[i:i + 200_000] = wts @ P
    T = out.reshape(h, w, 3)
    keep = 1 - ink
    L2 = L + s * k_L * keep * (T[..., 0] - L)
    a2 = a + s * k_ab * keep * (T[..., 1] - a)
    b2 = b + s * k_ab * keep * (T[..., 2] - b)
    return L2, a2, b2


def grade(rgb, strength=1.0, seed=1):
    rng = np.random.default_rng(seed)
    h, w, _ = rgb.shape
    scale = max(h, w) / 1376  # tune texture sizes to resolution
    lab = color.rgb2lab(rgb)
    L, a, b = lab[..., 0], lab[..., 1], lab[..., 2]
    C = np.hypot(a, b)
    hue = np.degrees(np.arctan2(b, a))
    s = strength

    ink = smooth(-L, -24, -12)  # 1 where L < 12, 0 above 24

    # 1. Rotate orange / tan hues (skin, wood) toward rosy brick-red, like Zelva skins.
    skinish = smooth(hue, 38, 48) * (1 - smooth(hue, 72, 85)) * smooth(C, 10, 20)
    hue = hue - s * 9 * skinish
    a = C * np.cos(np.radians(hue))
    b = C * np.sin(np.radians(hue))

    # 2. Tone: keep a cream highlight ceiling, nothing pure white.
    Lt = np.minimum(L, 100 - s * 12 * smooth(L, 80, 100))

    # 3. Shadows go cool plum / indigo; near-neutral brights get a faint lavender tint.
    sh = smooth(-L, -60, -35) * (1 - ink)
    a = a + s * 3 * sh
    b = b - s * 12 * sh
    neutral_bright = smooth(L, 75, 90) * (1 - smooth(C, 6, 14))
    b = b - s * 5 * neutral_bright
    a = a + s * 1.5 * neutral_bright

    # 4. Pull every colour toward the measured Zelva palette (style/zelva_palette.png).
    #    Soft nearest-swatch match, weighted on hue/chroma more than lightness, so a
    #    pixel keeps its value but takes the palette's muted, chalky colour.
    Lt, a, b = palette_pull(Lt, a, b, s, ink)

    # 5. Ink becomes warm violet near-black (#19171B is about L 9, a 2, b -3).
    Lt = Lt * (1 - ink) + 9 * ink
    a = a * (1 - ink) + 2 * ink
    b = b * (1 - ink) - 3 * ink

    out = color.lab2rgb(np.dstack([np.clip(Lt, 0, 100), a, b]))

    # 6. Halation: bright areas bleed a warm red-orange glow past their edges.
    lum = out @ np.array([0.2126, 0.7152, 0.0722])
    bright = smooth(lum, 0.62, 0.9)
    glow = gaussian_filter(bright, 18 * scale) + 0.5 * gaussian_filter(bright, 45 * scale)
    tint = np.array([1.0, 0.55, 0.32])
    out = 1 - (1 - out) * (1 - s * 0.14 * glow[..., None] * tint)  # screen blend

    # 7. Texture: paper mottling, fine grain, sparse dust specks.
    mott = gaussian_filter(rng.standard_normal((h, w)), 9 * scale)
    mott /= mott.std() + 1e-9
    grain = gaussian_filter(rng.standard_normal((h, w)), 0.6 * scale)
    grain /= grain.std() + 1e-9
    tex = s * (0.012 * mott + 0.009 * grain)
    out = out * (1 + tex[..., None])
    n_specks = int(s * 900 * (h * w) / 1e6)
    ys = rng.integers(0, h, n_specks)
    xs = rng.integers(0, w, n_specks)
    dark = rng.random(n_specks) < 0.6
    for y, x, d in zip(ys, xs, dark):
        r = max(1, int(rng.integers(1, 3) * scale))
        y0, y1, x0, x1 = max(0, y - r // 2), min(h, y + r // 2 + 1), max(0, x - r // 2), min(w, x + r // 2 + 1)
        if d:
            out[y0:y1, x0:x1] *= 0.82
        else:
            out[y0:y1, x0:x1] = out[y0:y1, x0:x1] * 0.7 + np.array([0.92, 0.85, 0.78]) * 0.3

    # 8. Soft vignette.
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / np.sqrt(2)
    out = out * (1 - s * 0.22 * smooth(d, 0.45, 1.0))[..., None]

    return np.clip(out, 0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inputs', nargs='+')
    ap.add_argument('-o', '--out', required=True)
    ap.add_argument('--strength', type=float, default=1.0)
    ap.add_argument('--seed', type=int, default=1)
    args = ap.parse_args()
    os.makedirs(args.out, exist_ok=True)
    for p in args.inputs:
        rgb = np.asarray(Image.open(p).convert('RGB')).astype(np.float64) / 255
        out = grade(rgb, args.strength, args.seed)
        name = os.path.splitext(os.path.basename(p))[0] + '_zelvagrade.png'
        Image.fromarray((out * 255 + 0.5).astype(np.uint8)).save(os.path.join(args.out, name))
        print(os.path.join(args.out, name))


if __name__ == '__main__':
    main()
