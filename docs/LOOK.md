# The shared look

The place you are playing in dresses every window. Vassalia already had carved frames for its lands, so Agora, Yew and Concord's strip put on the same ones: the same battlements, plates, main button, lettering and light. Each game keeps its own pictures, creatures, maps and rules.

| Match | Folder | Colours |
|---|---|---|
| 1 | `look/ur` | Glazed lapis and gold, as Iraq has now |
| 2, Birkleyn | `look/hasankeyf` | Grey stone, silver, snowmelt blue |
| 3 | `look/hegra` | Red sandstone and desert gold |
| 4 | `look/susa` | Turquoise tile and saffron |
| 5 | `look/babylon` | Lapis battlements on baked brick, palm green |
| 6 | `look/qurna` | Reed green, silver, pale water |

## Turning it off

The battlement button in Concord's strip. It changes every open window at once and is remembered (`concord.look` in the browser). With it off, each game looks exactly as it does on its own page.

## The files

- `look/places.js` holds every colour. Change a place there.
- `look/look.js` runs first in each linked game. It hands out the colours, frames and lettering.
- `look/agora.css` and `look/yew.css` fit them to those two games. Vassalia needs no stylesheet, only its own names filled in.
- `look/table.js` and `look/table.css` dress Concord's strip.
- `look/build/sheets.py` makes the pictures in `look/<place>/` from Vassalia's own frames. It needs Pillow, numpy and the Anatolia repo beside this one. You only run it again if those frames change.

No game file is changed. Agora's style list gains one entry while the look is on, and the player's own choice of style is never written over.
