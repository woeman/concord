# The shared look

The place you are playing in dresses every window. Vassalia already had carved frames for its lands, so Agora, Yew and Concord's strip put on the same ones: the same battlements, plates, main button, lettering and light. Each game keeps its own pictures, creatures, maps and rules.

| Match | Folder | Colours |
|---|---|---|
| 1 | `look/ur` | The carved look: weathered limestone, slate, old bronze, a little worn glaze |
| 2 | `look/hasankeyf` | Grey stone, silver, snowmelt blue |
| 3 | `look/hegra` | Red sandstone and desert gold |
| 4 | `look/susa` | Turquoise tile and saffron |
| 5 | `look/babylon` | Lapis battlements on baked brick, palm green |
| 6 | `look/qurna` | Reed green, silver, pale water |

## The carved look

Match 1 wears a newer, graver look. Agora sets its tone. Agora keeps its own Quiet Stone, and Vassalia, Yew and the strip are cut to match it: thin stone round dark slate, one line of rosettes, winged bulls and dragons in low relief along the foot of the board, pale letters in Cinzel. The other five places still wear the first look.

- A place wears it when it has `carved: true` in `look/places.js`. Its stylesheets are in `look/carved/`.
- `look/carved/board.js` redraws the number stones, army counts and capitals on Vassalia's 3D land. It keeps the game's own beside them, so the off switch still brings those back.
- `look/build/regalia.py` makes the pictures and `look/build/carve.py` cuts the stone. They need Pillow, numpy, scipy, the Agora repo beside this one and Noto Sans Cuneiform. `look/build/depths.mjs` takes the side view of a 3D model that a relief is cut from.
- The stone at the foot of the left wall carries what Ur-Nammu stamped on his bricks at Ur, about 2100 BC: "For Nanna, his king, Ur-Nammu, king of Ur, built his temple." Text: [CDLI P226754](https://cdli.earth/P226754). The brick goes on to say he built the wall of Ur, which is left out.
- The winged bull is cut from a free model (CC0) by painterhani on [Meshy](https://www.meshy.ai/posts/019fefef-2202-72e7-a14c-901345b7d9db). The dragon is Agora's own mushussu. The winged main button and the owls are Agora's. The cuneiform is drawn with [Noto Sans Cuneiform](https://fonts.google.com/noto/specimen/Noto+Sans+Cuneiform) (Open Font Licence); only the picture is kept here, not the font.

## Turning it off

The battlement button in Concord's strip. It changes every open window at once and is remembered (`concord.look` in the browser). With it off, each game looks exactly as it does on its own page.

## The files

- `look/places.js` holds every colour. Change a place there.
- `look/look.js` runs first in each linked game. It hands out the colours, frames and lettering.
- `look/agora.css` and `look/yew.css` fit them to those two games. Vassalia needs no stylesheet, only its own names filled in.
- `look/table.js` and `look/table.css` dress Concord's strip.
- `look/build/sheets.py` makes the pictures in `look/<place>/` from Vassalia's own frames. It needs Pillow, numpy and the Anatolia repo beside this one. You only run it again if those frames change.

No game file is changed. Agora's style list gains one entry while the look is on, and the player's own choice of style is never written over.
