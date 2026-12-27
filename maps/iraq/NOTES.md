# Iraq (match 1, dressed by Concord)

Map id `irq`. The map, rules, houses and pictures are Vassalia's own. `look.js` here changes only what the 3D board looks like, and only inside Concord. Vassalia's own Iraq is untouched.

- **The idea.** Iraq in mid-morning, top to bottom: snow and oak in the north, wheat below it, date country between the rivers, reeds in the south, open desert in the west. It must not be taken for Babylon (one city at dusk) or the marshes (water and mist).
- **The rivers.** The Tigris and Euphrates are laid along their true courses and routed round hills and towns, then joined at Al-Qurnah. The narrow fields run back from the water, as they do in the south, instead of the game's squares round a town.
- **Two kinds of village.** Mud brick and palm on the plain; stone under the hills in Duhok, Erbil, Sulaymaniyah, Halabja, Nineveh and Kirkuk.
- **It loads early.** Vassalia builds its first board as `js/ui.js` loads, so `play/door.js` puts this file straight after `js/world3d.js`. Any later and the first board has the old look.
- **Model names start `mes-`.** Names starting `irq-` are Vassalia's, and the two would clash.
- **Trees.** A land's list may use broad, poplar, palm, scrub and reed. Oak and tamarisk have no tint in the game and stop the board.
- **If a model can't be fetched**, the piece is left out and the console says so. The game still plays.
- `window.__irqLand` lists what was placed where, for tests.

To remake the models (Blender as a Python module; then `npm i meshoptimizer` in a scratch folder, and run the second line from there):

```
python3 build/iraq.py models [names]
node lean.mjs in.glb out.glb 0.45 0.02      # small pieces; the big sights use 0.5 0.006
```

Drawing it costs about a quarter more time than before in cloud Chromium with no graphics card (medium quality, from far). Not measured on a real graphics card.
