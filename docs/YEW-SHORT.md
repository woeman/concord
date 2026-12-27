# The five short Yew battles

One short battle for each Saga match in the Middle East that has no full one. The folder is `yew-short/`; one page plays all five:
`yew-short/index.html?battle=<id>`. They use Yew's rules, sounds and faces, patched the way `yew-mideast/` is.

| Match | id | Place | What is new | State |
|---|---|---|---|---|
| 1 The Sundering | `sundering` | the quay at Ur | a tide that runs in and out; shut the tide gate | ready |
| 2 The Drowned Shrine | `shrine` | the gorge of the Tigris Tunnel | lamps that go out; archers can't aim in the dark | rules done |
| 3 The Buried Treasury | `treasury` | Hegra | they come to carry chests away | rules done |
| 4 The Sun Court | `court` | the king's hall at Susa | bronze mirrors | rules done |
| 6 The Confluence | `confluence` | Qurna | the last wave has your own faces; lower the bows | rules done |

## How it is built
- `data/` the battles, all numbers and words. `sim/works.js` each battle's own rule. `render/places/` each place.
- `render/limbs.js`, `heads.js`, `weapons.js`, `skin.js`: the people. Yew's distant billman was rough up close, so his body, arms,
  clothes and arms are drawn new on the same bones. Only the archers, who are Yew's own lost company, keep their models.
- `over/` and `index.html` are made by `YEW=<yew checkout> node tools/copies.mjs`. Never edit them by hand.
- Test: `node tests/yew/short.test.mjs [runs] [battle]`.
- Saves: every key starts with `concord-`, so Yew's own saves are not touched.

## On record and invented
Each `render/places/*.js` opens with what is on record about the place and what is ours. The enemy is never a real people: silt,
river, sand, stone and reed.

## Models from other people
From Meshy's community pages, each marked CC0 there on 27 December 2026. No credits were spent. Files in `yew-short/models/`.

| File | Author | Page |
|---|---|---|
| heron | bk2sanity | https://www.meshy.ai/posts/019ec59a-3b70-788f-b831-a67475d608ff |
| goat | aromo1606 | https://www.meshy.ai/posts/01a0917a-ad83-71c8-8ed1-aaf5a111a739 |
| donkey | dragonscp0.9 | https://www.meshy.ai/posts/019b6c8f-5915-7478-a7dc-5046dc23cc94 |
| camel | luka.artist75 | https://www.meshy.ai/posts/01a217c4-223d-73c7-a955-c76b7a11832c |
| caravan-camel | Drift Lab 60 | https://www.meshy.ai/posts/01a1f9f1-b31a-7507-9aee-9827f07387b8 |
| buffalo | nguyenngu7292 | https://www.meshy.ai/posts/019fc6ee-ab47-7b30-be50-fec1ce36466d |

Everything else is drawn in code. The end pictures and card borders in `yew-short/art/` were made from the game itself and from Yew's own parchment.
