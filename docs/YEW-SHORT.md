# The five short Yew battles

One short battle for each Saga match in the Middle East that has no full one. The folder is `yew-short/`; one page plays all five:
`yew-short/index.html?battle=<id>`. They use Yew's rules, sounds and faces, patched the way `yew-mideast/` is.

| Match | id | Place | What is new | State |
|---|---|---|---|---|
| 1 The Sundering | `sundering` | the quay at Ur | a tide that runs in and out; shut the tide gate | ready |
| 2 The Drowned Shrine | `shrine` | the gorge of the Tigris Tunnel | lamps that go out; archers can't aim in the dark | ready |
| 3 The Buried Treasury | `treasury` | Hegra | they come to carry chests away | ready |
| 4 The Sun Court | `court` | the king's hall at Susa | bronze mirrors | ready |
| 6 The Confluence | `confluence` | Qurna | the last wave has your own faces; lower the bows | ready |

## How it is built
- `data/` the battles, all numbers and words. `sim/works.js` each battle's own rule. `render/places/` each place.
- `render/limbs.js`, `heads.js`, `weapons.js`, `skin.js`: the people. Yew's distant billman was rough up close, so his body, arms,
  clothes and arms are drawn new on the same bones. Only the archers, who are Yew's own lost company, keep their models.
- `over/` and `index.html` are made by `YEW=<yew checkout> node tools/copies.mjs`. Never edit them by hand.
- Test: `node tests/yew/short.test.mjs [runs] [battle]`. Use 4 runs or more; one run can't compare win rates.
- Saves: every key starts with `concord-`, so Yew's own saves are not touched.

## How the companies stand, and what moves

- `render/ranks.js` draws each man a little away from where the rules have him. The order opens on the march and as the eye rises, because men are drawn larger from high up and a tight block closed into one lump. It closes again before the lines meet. The rules never read it, so the battles play as before, and from your own bow every enemy stands exactly where he can be hit.
- No two men are of a height. When nothing is coming, yours stand turned a little this way and that.
- One man leads each company, in a cloak, a few paces ahead (`cloak` in `render/life.js`). Archers have a leader out in front, without the cloak. Companies made up only of carriers have none.
- Each of theirs has a shade of its own, and about a third of your spearmen wear whole dyed cloth (`render/skin.js`). The banners they carry stream in the wind.
- Each place has its own birds (`BIRDS` in `render/life.js`): gulls, ravens, vultures, doves, herons. They are worked out on the graphics chip.
- `finish.js` had a rounding fault that drew dark lines across flat water. Its half-size picture now reads from the middle of each dot.

## Light, sky and ground
All six battles, the Ishtar Gate included, share one look. `tools/light.mjs` lists what it changes in Yew's files.

- `render/heavens.js` the sky, and a small picture of the whole sky that water and wet ground reflect.
- `render/water.js` the sea, rivers and pools. `render/finish.js` the last stage: shade where things touch the ground, haze, sun shafts, glow and the colour of the place. It drops the costly parts first when Yew's pacer lowers the sharpness.
- Each place sets its own, in `render/places/*.js` (the gate in `yew-mideast/render/land.js`): `sun` where it stands, `weather` how much cloud and its shape, `sheen` how much wet ground reflects, `calm` how flat the water is, `wash` the colour of the tide, `finish` haze, glow, shafts, contrast and tints, `close` the fine detail of the ground near the camera, `moods` the light of each wave.
- `WEAVES` in `render/skin.js`: the cloth of each place's spearmen.
- When taking pictures with a stepped clock, let the 512 by 256 sky picture draw too, or water keeps the last wave's sky.

## On record and invented
Each `render/places/*.js` opens with what is on record about the place and what is ours. The enemy is never a real people: silt,
river, sand, stone and reed.

## Where the history lines come from
Checked 27 December 2026.
- Ur: the flood silt of 1929 and what lay under it, [Biblical Archaeology Society](https://library.biblicalarchaeology.org/sidebar/the-ur-flood-uncovering-the-deluge). The king list, line 39, [ETCSL, Oxford](https://etcsl.orinst.ox.ac.uk/section2/tr211.htm).
- The Tigris Tunnel: [Mapping Mesopotamian Monuments, Columbia](https://mcid.mcah.columbia.edu/mapping-mesopotamian-monuments/birkleyn-reliefs).
- Hegra: the curses, [Livius](https://www.livius.org/sources/content/nabataean-inscriptions). The largest tomb, never finished, [World History Encyclopedia](https://www.worldhistory.org/image/18501/tomb-of-the-lion-of-kuza-hegra/). Cut from the top down, [My Modern Met](https://mymodernmet.com/qasr-al-farid-the-lonely-castle-saudi-arabia).
- Susa: columns of 21 metres with bulls, [World History Encyclopedia](https://www.worldhistory.org/image/10553/the-apadana-of-the-palace-of-darius-in-susa/). The archers, [Encyclopaedia Iranica](https://www.iranicaonline.org/?p=1214). Hammurabi's stone, carried off by Shutruk-Nahhunte, [Louvre](https://www.louvre.fr/en/the-code-of-hammurabi); it probably first stood at Sippar, not Babylon, [Münster](https://www.uni-muenster.de/Altoriental/institut/sammlung/foyer/Kodex_Hammurapi.html).
- Marsh reed halls, at least 5,000 years, and the Uruk carving of one: [Wikipedia](https://en.wikipedia.org/wiki/Mudhif).

- Also: Ur by the sea once and in the desert now, [Wikipedia](https://en.wikipedia.org/wiki/Ur). The builder's law, number 229, [Avalon Project, Yale](https://avalon.law.yale.edu/ancient/hamcode.asp). Ibn Sina's floating man, [Wikipedia](https://en.wikipedia.org/wiki/Floating_man).

## Shared with the Ishtar Gate
`yew-mideast/` now uses this folder's people, palms, reeds and mud houses (`tools/men.mjs` there says which rows). Change them here
and look at both. After a change to either `changes.mjs`, run both `copies.mjs`. Test the gate with `node tests/yew/ishtar.test.mjs`.

## Still open
- Nobody has played these through by hand. The numbers were set with scripted play.
- Speed is untested on a real graphics card or a phone.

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
