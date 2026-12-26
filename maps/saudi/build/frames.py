"""Recuts Vassalia's own Iraq frames as red sandstone for Saudi Arabia: the blue glaze becomes stone, the gold and turquoise stay.
    python3 maps/saudi/build/frames.py ../Anatolia/assets/ui/irq maps/saudi/ui
The frames are part of Vassalia. w-statue (Iraq's spiral minaret) is left out: build/art.mjs draws ours."""
import sys, pathlib
import numpy as np
from PIL import Image

src, out = map(pathlib.Path, sys.argv[1:3])
out.mkdir(parents=True, exist_ok=True)
STONE = np.array([[20, 9, 5], [84, 38, 20], [158, 84, 46], [214, 142, 90], [246, 214, 170]], float)  # dark to light
for f in sorted(src.glob('*.webp')):
    if f.stem == 'w-statue': continue
    im = np.asarray(Image.open(f).convert('RGBA')).astype(float)
    r, g, b, a = np.moveaxis(im, 2, 0)
    top, low = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    blue = np.clip((b - np.maximum(r, g * 0.98)) / np.maximum(top, 1) * 3.2, 0, 1)      # how blue the pixel is, 0 to 1
    lum = np.clip((0.25 * r + 0.35 * g + 0.4 * b) / 175, 0, 1) * (len(STONE) - 1)        # blue reads dark, so weigh it up
    i = np.minimum(lum.astype(int), len(STONE) - 2); t = (lum - i)[..., None]
    stone = STONE[i] * (1 - t) + STONE[i + 1] * t
    rgb = im[..., :3] * (1 - blue[..., None]) + stone * blue[..., None]
    Image.fromarray(np.dstack([rgb, a]).round().clip(0, 255).astype('uint8')).save(out / f.name, quality=90, method=6)
