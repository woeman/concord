# The flood

The picture behind the first page, the opening, the brief and the ending. WebGL 2, no library, about 3.6 MB in all. The first place loads first; the rest follow.

- `flood.js`: the engine. `WEATHER` holds each place's colours, rain or snow or sand, wind, haze, palms, reeds, and how far back we stand.
- `paint.js`: the sky, sea, stone, reeds, fire, rain, lightning and lens.
- `*.bin`: the six places and one surprise, each with a small distance field that gives the lamp its soft shadows. Made by `build/sculpt.py`.
- `grain.webp`, `beasts.webp`: made by `build/textures.py`. `still.jpg` is shown where WebGL 2 is missing.
- `lab/flood.html?n=1` to `6` shows the scene alone.

To change a shape: `python3 -I build/sculpt.py ur` (needs numba, scikit-image, fast-simplification).

## Speed

- On an M2 MacBook Air: 9.3 ms a picture at the largest size it uses (1.75 million pixels), 5.9 ms at 0.75 million. Measured 27 Dec 2026 in a pane that was out of sight, waiting for the graphics card each time. The frame rate on screen has not been watched.
- It stops, and gives back its memory, when a match begins. After 25 seconds with nobody moving it halves its pictures.
- If a machine falls behind it paints fewer pixels. If it can't manage four pictures a second it becomes a still, repainted when something is chosen. Reduced motion gets the same still from the start.
- Images are read with `createImageBitmap`. `decode()` never finishes in a page that is out of sight, which left the screen black.
