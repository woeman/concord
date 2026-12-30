# Sheba · Stone and Water

**Private production proposal · 29 December 2026 · Yemen only**

Follow the two stone outlets from the dam to the gardens, with Marib to the east. The dry flood bed runs between the channels. Keep the land open around these four sights for the nameplates, counters and flags that Vassalia draws.

This folder belongs under Concord at `maps/yemen/`. It depends on Concord’s common scripts and a sibling copy of Vassalia named `Anatolia`. The ZIP contains only the Yemen folder. The shared tables, campaign, locks and sibling games are unchanged. No release or public submission of this build.

## Design record

The approved direction on 29 December 2026 covers the [painting](https://github.com/woeman/concord/blob/7965301824a543d187e0c35b976edda6f46166b2/helpers/inbox/maps/yemen-1-look.png), [words](https://github.com/woeman/concord/blob/206cd3afe39c0981085efd576de80ceedc741e18/helpers/inbox/maps/yemen-words.mjs), [model sheets and notes](https://github.com/woeman/concord/blob/c0e13d5397bae70af7f308bec1e41681014f57f9/helpers/inbox/maps/yemen-5-handover.md) and [ground, morning light and frame](https://github.com/woeman/concord/blob/c0e13d5397bae70af7f308bec1e41681014f57f9/helpers/inbox/maps/yemen-4-look.md). The implementation and quick setting below are proposals for review.

- [SOURCES.md](SOURCES.md) records the evidence and limits for the words, including the garden names, uncertain locations and products. Each model’s shape references and caveats are in the linked sheet index. This mixes periods by design. The matched gates, reconstructed roofs, compressed terrain, colours, emblems, events and allocations are design ideas. Treat the harvest and resting caravan as scenes with no verified precise site.
- [map.js](map.js) comes from [build/words.mjs](build/words.mjs) and [the board](../../helpers/maps/boards/yem.json). Sheba starts at Marib. There are 31 lands in seven regions, eight separate starting seats, 13 food, nine materials, nine gold and seven highlands. The Great Dam and both gardens are the three keys. Aden–Qana is the only ship connection.
- [look.js](look.js) sets seven palettes, with a flat bed between the dam shoulders. It draws the wadis, canals, road, western mist and adjoining land from the [layout](../../helpers/maps/layouts.json). It trims extra scenery near the main subjects. Barran, Awam and Sirwah are static archaeological details with no separate action, reward or target. The map adds glints at the gates, smoke at Marib, a boat at Qana and two kites at Wadi Doan. The motion hooks respect reduced motion at scene creation.
- [build/models/](build/models/) supplies 20 sights and ten shared pieces. [models/](models/) holds 30 packed files. [build/ui-design.mjs](build/ui-design.mjs) supplies the frame artwork for 30 WebP files in [ui/](ui/).
- [index.html](index.html) requests the sibling game, loads the map after the roster, then the shared scripts, the local look and the link drawing. It prefixes storage keys with `concord.yemen.`. Review it in a private same-origin checkout with complete game assets.

## Stone and Water · art proposal

The aim is to see how the water reaches each garden even at board distance. In the close views, look at the two stepped outlets, irregular masonry, darker footings, worn channel edges and the dry floor between the gates. Banks follow the same curves as the painted canals. The garden pieces now have layered palms, fruit trees, ridged planting beds and short inlet channels.

The western terraces follow broken rock ledges. Marib and Shibam have deeper rooflines, parapets, doorways and openings in the plaster. A lower ridge opens the foreground at Shibam. The Qana warehouse stands above dark landing steps beside a boat with a tied load. Rain grooves, rock spurs, beach stones and low planting break up the broad surfaces. All these forms and materials are visual ideas. No new historical assertions or changes to the approved text are intended.

| Revised model | Packed triangles per copy |
|---|---:|
| Dam | 13,832 |
| Garden | 14,989 |
| Terraces | 7,935 |
| Marib | 10,709 |
| Shibam | 11,373 |
| Qana | 8,076 |
| Boat | 1,422 |

The [garden sheet](https://github.com/woeman/concord/blob/c0e13d5397bae70af7f308bec1e41681014f57f9/helpers/inbox/maps/yemen-3-garden.md) proposed 8,500 triangles per garden. This version spends 6,489 more in each of two places. It stays below the guide’s general 15,000 target. For review, judge the foliage at ordinary zoom and measure the cost on the target device. If simplification is needed, keep the canopy outline and watercourses and reduce the smallest fruit clusters first.

## Earlier Dawn landscape · 29 December 2026

The first review used isolated peaks on mostly flat ground. Dawn introduced a continuous height field cut to the original land shapes. The stepped western fields, dunes, red ridges and wadi walls rise from 24 of the 31 land pieces. Their sides retain the original bevel. The terrain falls away at borders, channels, number positions and landmark bases. The two bands of mist stay still. Extra planting shares a mesh on each land. The broken stones on the seaward edge share a separate mesh.

At the dam, look for a dry strip between the two irrigated areas. At Shibam the idea is a low green floor between taller walls. At Qana the sea changes from deep blue through turquoise to foam at the dark rocks. The heights, rock layers, plantation patterns, waterways and scale are artistic choices. Dawn preserved the board, game words, rules, model files and frame artwork. Stone and Water retains those decisions and revises seven of the models.

The three files in [land/](land/) load alongside the models. The ground painting is 3,870 × 2,880, the half-cell elevation grid is 517 × 385 with 24 steps per height unit, and the coastal tint and foam mask is 1,800 × 1,320. The original ground drawing and sea remain available if that artwork fails to load. The review scene uses an offline approximation of the water and sunlight.

## Rebuilding

Base revisions are [Concord 41f8d22](https://github.com/woeman/concord/tree/41f8d22c82600a93285ebea1950c6bde8593ec43) and [Anatolia b187bef](https://github.com/woeman/Anatolia/tree/b187befe7c260e3d10216381e0c75a5f627e4324). Follow the [map guide](../../helpers/CHATGPT-MAPS.md#for-codex-or-whoever-writes-the-code) and [map format](../../docs/MAPS.md). Respect the requirement for same-day permission before running Blender or simulations on the owner’s Mac.

Run from the Concord root. The approved words are included here so the build is independent of any earlier design branches. For the landscape only, run the two commands after the map builder. These use Node, Sharp and a C++17 compiler. The compiler can be set with `CXX`. [build/seats.json](build/seats.json) lists the landmark name, X, Z, scale and rotation on each land. Keep its 39 entries in sync with `pads` in [look.js](look.js). The terrain builder checks both lists and the underlying land before it paints the relief. The standard UI builder needs Playwright, Chromium and Python with Pillow, NumPy and SciPy. For Blender use Pillow compatible with its embedded Python and set `YEM_LIB` to that site-packages directory if needed.

```sh
set -eu
node helpers/maps/check-words.mjs maps/yemen/build/words.mjs helpers/maps/boards/yem.json
node maps/iran/build/make.mjs maps/yemen/build/words.mjs helpers/maps/boards/yem.json maps/yemen/map.js "Sheba, for Vassalia"
node maps/yemen/build/terrain.cjs
node maps/yemen/build/shelf.cjs
node maps/iran/build/ui.mjs maps/yemen/build/ui-design.mjs maps/yemen/ui
OUT="$(mktemp -d)"
export IRAN_TEX="$OUT/tex"
mkdir -p "$IRAN_TEX"
blender -b --factory-startup -t 4 --python-exit-code 1 -P maps/yemen/build/models/make.py -- "$OUT" all
python3 maps/iran/build/models/slim.py "$OUT" maps/yemen/models 768 85
mkdir -p "$OUT/stone"
for name in dam garden terraces marib shibam qana boat
do
    cp "$OUT/$name.glb" "$OUT/stone/"
done
python3 maps/iran/build/models/slim.py "$OUT/stone" maps/yemen/models 1024 90
node tests/iran/check.mjs maps/yemen/map.js yem
node tests/iran/balance.mjs maps/yemen/map.js yem 4000
```

To rebuild only the seven revised models, use `dam,garden,terraces,marib,shibam,qana,boat` in place of `all` with a fresh output directory. Skip the 768-pixel packing step in that case. Keep the full-size exports outside the repository. This build used Blender 5.3.1. The local UI export used Sharp for SVG masks and temporary C and NumPy equivalents for three SciPy routines because Chromium could not start and SciPy was unavailable. The standard export may vary slightly. Inspect the joins and panel opacity when repeating it.

## Evidence and open work

| Check | Observation |
| --- | --- |
| Words and board data | The words check and board validator completed. The smallest land, Tihama, contains 678 cells. |
| Normal simulations | In 4,000 four-house games Sheba won 111 of 500 appearances (22.2%). The Sulayhids led with 508 of 1,701 appearances (29.9%). Their ratio to an even share was 1.19. |
| Quick simulations | Proposed nine rounds with one extra unit of each resource for the player. Following hints, Sheba won 57% of 500 runs. Across 4,000 runs the average was 56% and the house range was 52–60%. These are automated outcomes. |
| Models | One copy of each packed mesh totals 140,137 triangles. Reviewed the models close up and at small size. All 30 loaded in a Node scene reconstruction with 39 groups across 31 lands at all three settings. |
| Scene estimate | At 1,920 × 1,200 and pixel ratio 1, the earlier high setting gave 484,700 triangles and 376 estimated draw calls. Dawn gave 572,982 and 372 on high. Stone and Water gave 642,671 and 372 on high, 639,729 and 370 on medium, 620,142 and 339 on low. Starting the medium scene before the artwork finished loading gave 639,721 and 366. Decorations can vary slightly between runs. |
| Remaining performance risk | The [guide](../../helpers/CHATGPT-MAPS.md#the-order) gives Iran at 844,000 triangles and 236 draws. Yemen is below the approximate 700,000 geometry target. The estimated draw count is high. The counter used Three.js scene traversal, visible passes and a stand-in renderer. It excludes GPU work and shadow passes. Measure on the same renderer and device before comparing speed. |

The private companion review includes the full board in `Sheba-Stone-and-Water.png`, two close views in `Sheba-Sluices.png` and `Sheba-Shibam.png`, nine paired compositions in `Sheba-Stone-and-Water.html` and the editable `Sheba-Stone-and-Water.blend` with 13 cameras. In the viewer, press C for a sliding comparison with Dawn. Keys 1 to 9 choose a view. Four of the Dawn views use new matching cameras on the previous scene. The lighting, focus and rendering resolution can differ between versions. The renders use the assembled terrain, model positions, drawn ground, planted meshes and full-size model exports. Blender approximates the lighting, sea, surface response and mist. The images omit the game interface and counters. The frame proof from the first review is separate. The normal and quick figures above come from the earlier rules work. This art revision leaves the rules untouched. Browser startup and local page access were blocked, so there is no in-game capture, frame-time result or end-to-end assessment.

**Next review** — In a private browser environment, inspect `maps/yemen/?easy=yem` and `maps/yemen/?watch=yem` with the full sibling game. Check House and province panels, legibility around Marib, all three key counters, zoom, the inland edges, reduced motion and isolated saves. Capture actual frame times, triangles and draws at normal zoom and close up. If draws are expensive, first group repeated static scenery with the same material and preserve per-land selection and lift behaviour.

## Proposed integration lines only

These four shared files were left untouched. The local page already sets light and day values in memory. If a later integration moves these entries into shared tables, remove the duplicate registrations from the local script once the common entries are present.

**[play/door.js](../../play/door.js)** — Add this property inside `MAPS`.

```js
yem: ['yemen'],
```

**[shell/places.js](../../shell/places.js)** — Only for the future ten-match campaign. The existing sixth entry is Qurna. Preserve it in the current campaign. Add the key to `MADE` and use these map fields on the future Yemen entry, retaining its own campaign coordinates, story, battle and mode when supplied.

```js
MADE.add('yem');
// Fields for the future Yemen entry in PLACES
{ n: 6, place: 'Marib', land: 'Yemen', map: 'yem', house: 'Sheba', head: 1 },
```

**[maps/light.js](../light.js)** — Proposed property in `LOOKS`.

```js
yem: {
    sun:[.913,.326,.245],sunCol:'#FFD89C',sunK:3.95,sky:['#7892AF','#f3d7b6','#75563d'],skyK:1.04,
    haze:['#b8cbd4','#ffd89c',.135],mist:['#b8cbd4',0],shade:[.94,.99,1.14],glow:[1.04,1.0,.94],
    water:['#102f52','#19586b','#2b989e'],foam:.36,shine:['#134568','#e4cfad',.29],
    land:[[.84,.9,.88],[1.06,1.01,.93],.46,.65],sat:1,bank:['#b3734e','#492d27'],leaf:'#dbc470',
    wind:['#ecd5ab','#d39c57','#a75835'],trees:['palm','broad','olive']
  },
```

**[maps/alive.js](../alive.js)** — Proposed property in `DAY`. Leave `LIFE.yem` unset. The four local movement cues attach directly to their landmarks.

```js
yem: {
    sun:[.83,.51,.22],sunCol:'#ffe4ba',sunK:3.35,haze:['#b8cbd4','#ffdfa4',.12],mist:['#b8cbd4',0],
    shade:[.96,1,1.09],glow:[1.03,1,.97],hor:'#f3d7b6',dim:1
  },
```
