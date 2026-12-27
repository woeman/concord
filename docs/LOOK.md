# The shared look

The place you are playing in dresses every window: thin carved stone round a dark field, one line of small signs, beasts in low relief along the foot of the board, pale letters in Cinzel. Agora's own Quiet Stone sets the tone, and Vassalia, Yew and Concord's strip are cut to match it. Each game keeps its own pictures, creatures, maps and rules.

| Match | Folder | Stone and glaze | Sign | Beasts |
|---|---|---|---|---|
| 1 Ur | `look/ur` | Limestone, slate, worn lapis | Rosette | Winged bulls, dragons |
| 2 Turkey | `look/hasankeyf` | Grey stone, snowmelt | Eight-pointed star | Horsemen, leopards |
| 3 Hegra | `look/hegra` | Red sandstone, umber | The stepped battlement of its tombs | Camels, leopards |
| 4 Susa | `look/susa` | Pale stone, old turquoise | Lotus wheel | Goats, winged bulls |
| 5 Babylon | `look/babylon` | Baked brick, worn lapis | Rosette | Dragons, bulls, as on the Ishtar Gate |
| 6 The marshes | `look/qurna` | Reed green, silver | Water lily | Buffalo, herons |

## Five stones

The player chooses what it is all cut from: **slate** (the place's own colours, above), **basalt**, **limestone**, **clay** or a **manuscript** in ink on parchment. In the last four the stone is the same everywhere, and the place keeps its glaze, sign and beasts. Those pieces are in `look/themes/<theme>/`, and what differs by place in `look/themes/<theme>/<place>/`.

- The row of stones is on the page before each match, and behind the battlement button in the strip (`look/pick.js`). The strip also offers each game's own look.
- The choice is kept in the browser (`concord.theme`; `concord.look` is `off` for each game's own look). Every open window changes at once.
- A theme also calms the map's water (`sea`, read by `maps/light.js`) and grades Agora's floor (`floor`).
- Limestone and manuscript are light with dark letters. They add `look/carved/day-<game>.css` and mark the page `data-day`. Agora's menus stay on dark stone there, because they use many pale colours.

**Writing something new for a game window?** Take colours from the names `look.js` sets, never fixed ones: `--l-letter` and `--l-muted` for words, `--l-shine` for titles, `--l-field` or `--l-slab` behind them, `--l-panel` for the frame, `--l-end` and `--l-ink` for the thing to press.

## The files

- `look/places.js` holds every colour of every place and theme. Change them there.
- `look/look.js` runs first in each linked game and hands out colours, frames and lettering.
- `look/carved/` fits the look to each game. `board.js` redraws the number stones, army counts and capitals on Vassalia's 3D land and keeps the game's own beside them.
- `look/table.js` and `look/table.css` dress Concord's strip and the row of stones.
- `look/build/regalia.py` makes all the pictures and `carve.py` cuts the stone. They need Pillow, numpy, scipy, the Agora repo beside this one and Noto Sans Cuneiform. `depths.mjs` takes the side view of a 3D model that a relief is cut from.

After a change, run `tests/clear.mjs`, once plain and once with `THEME=limestone`.

## Sources

- The stone at the foot of the left wall at Ur carries what Ur-Nammu stamped on his bricks, about 2100 BC: "For Nanna, his king, Ur-Nammu, king of Ur, built his temple." Text: [CDLI P226754](https://cdli.earth/P226754). The brick goes on to say he built the wall of Ur, which is left out. The stones of the other five places carry their sign and water, and no writing.
- The beasts are cut from free models (CC0) on Meshy: [winged bull](https://www.meshy.ai/posts/019fefef-2202-72e7-a14c-901345b7d9db) by painterhani, [camel](https://www.meshy.ai/posts/01a1f9f1-b31a-7507-9aee-9827f07387b8) by Drift Lab 60, [leopard](https://www.meshy.ai/posts/01995e41-66cf-7902-8fdf-2e3d560ef787) by Tditom, [goat](https://www.meshy.ai/posts/01a0917a-ad83-71c8-8ed1-aaf5a111a739) by aromo1606, [heron](https://www.meshy.ai/posts/019ec59a-3b70-788f-b831-a67475d608ff) by bk2sanity, [buffalo](https://www.meshy.ai/posts/019fc6ee-ab47-7b30-be50-fec1ce36466d) by nguyenngu7292 and [horseman](https://www.meshy.ai/posts/019be83b-55f9-782c-976f-b6a5dabfb8f5) by Daneryx. The bull at Babylon is the buffalo. The dragon is Agora's own mushussu.
- The winged main button, the owls and the painted frames are Agora's.
- The cuneiform is drawn with [Noto Sans Cuneiform](https://fonts.google.com/noto/specimen/Noto+Sans+Cuneiform) (Open Font Licence). Only the picture is kept here.

No game file is changed. Agora's style list gains one entry while the look is on, and the player's own choice of style is never written over.
