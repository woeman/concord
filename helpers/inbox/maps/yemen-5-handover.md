# Yemen · Morning at the Great Dam

**Design handover · 29 December 2026**

Build the dam first. From the south, a player should be able to follow the two separate channels to the gardens and find Marib without reading a label.

[![The Great Dam, with two channels divided by the dry flood bed](./yemen-3-dam.png)](./yemen-3-dam.png)

## Decisions and status

| Work | Review state | Files |
| --- | --- | --- |
| 1 · Board painting | Approved 29 December 2026. Retain early light, western mist, separated gardens and the mixed-period skyline. | [yemen-1-look.png](https://github.com/woeman/concord/blob/7965301824a543d187e0c35b976edda6f46166b2/helpers/inbox/maps/yemen-1-look.png) · [yemen-1-plan.md](https://github.com/woeman/concord/blob/7965301824a543d187e0c35b976edda6f46166b2/helpers/inbox/maps/yemen-1-plan.md) · [PR 2](https://github.com/woeman/concord/pull/2) |
| 2 · Words | Approved 29 December 2026. Sheba begins at Marib. Retain the eight proposed seats and the Aden–Qana connection. | [yemen-words.mjs](https://github.com/woeman/concord/blob/206cd3afe39c0981085efd576de80ceedc741e18/helpers/inbox/maps/yemen-words.mjs) · [yemen-sources.md](https://github.com/woeman/concord/blob/206cd3afe39c0981085efd576de80ceedc741e18/helpers/inbox/maps/yemen-sources.md) · [PR 3](https://github.com/woeman/concord/pull/3) |
| 3 · Model sheets | Visual direction approved 29 December 2026. Use the notes to resolve differences between views. | 20 named sights and 10 smaller pieces on 22 sheets, with 22 notes below. |
| 4 · Ground, light and frame | Approved 29 December 2026. Retain the seven ground palettes, morning light and ibex frame. | [yemen-4-look.md](./yemen-4-look.md) · [yemen-4-frame.png](./yemen-4-frame.png) |
| 5 · Handover | Design approval recorded 29 December 2026. The production brief starts with the dam. | [yemen-5-handover.md](./yemen-5-handover.md) |

These three submissions contain 51 design files in total. The first four are linked at their original commits. This submission adds 47 files. The [board data](../../maps/boards/yem.json) and [layout](../../maps/yemen-layout.jpg) govern land positions and connections. All dimensions, materials and allocation figures below are proposals. No game files, scenes, meshes or performance results are included.

## Proposed build order

1. **Start at the water.** Set the main bank across the wadi. Orient each opening towards the correct bank. Lay in both gardens and Marib, using the approved painting for colour and the board for exact positions. Reserve the number, name and flag spaces first.
2. **Set the horizon of the board.** Add the western terraces and the Shibam skyline. Keep the two areas distinct through curved green shelves in the west and straight white roof edges in the east.
3. **Develop the local sights.** Work through the second and third groups below. Treat Barran, Awam and Sirwah as static archaeological scenery off the interaction areas. No targets, selection, benefits, damage, symbols or worshippers there.
4. **Fill gaps with the ten shared pieces.** Count existing scenery before adding houses or trees. Keep clear ground where a small model competes with a landmark. Add the water, road, morning light and movement described in the look sheet.
5. **Rebuild the four frame components** around opaque panels. Separate the corners from the repeating strip and leave all interface type to the game.
6. **When the Yemen build is requested by name**, follow the [builder section](../../CHATGPT-MAPS.md#for-codex-or-whoever-writes-the-code). The project owner retains decisions on implementation, review and release.

## Sheet index

Open a picture to inspect the large view and smaller angles. The large subject occupies roughly 80 pixels in most of the previews below. The tiny inset sizes within the art vary. The notes settle conflicts between views. All dimensions use the longest extent of that model as one unit, independent of its eventual placement size.

### First group · the four main silhouettes

| Sheet | What to preserve | File pair |
| --- | --- | --- |
| [<img src="./yemen-3-dam.png" alt="The Great Dam" width="132">](./yemen-3-dam.png) | **The Great Dam** · Start here. Two streams and a dry wedge. Set the front elevation first. | [yemen-3-dam.png](./yemen-3-dam.png) · [yemen-3-dam.md](./yemen-3-dam.md) |
| [<img src="./yemen-3-marib.png" alt="The walled city" width="132">](./yemen-3-marib.png) | **The walled city** · Gate, mound, one tall roof. Put palms against the north garden. | [yemen-3-marib.png](./yemen-3-marib.png) · [yemen-3-marib.md](./yemen-3-marib.md) |
| [<img src="./yemen-3-terraces.png" alt="The stepped hills" width="132">](./yemen-3-terraces.png) | **The stepped hills** · Six curved steps with dark rock exposed at one shoulder. | [yemen-3-terraces.png](./yemen-3-terraces.png) · [yemen-3-terraces.md](./yemen-3-terraces.md) |
| [<img src="./yemen-3-shibam.png" alt="The white crowns" width="132">](./yemen-3-shibam.png) | **The white crowns** · One jagged white line on nine adjoining towers. | [yemen-3-shibam.png](./yemen-3-shibam.png) · [yemen-3-shibam.md](./yemen-3-shibam.md) |

### Second group · stone, water and ports

| Sheet | What to preserve | File pair |
| --- | --- | --- |
| [<img src="./yemen-3-barran.png" alt="The six uprights" width="132">](./yemen-3-barran.png) | **The six uprights** · Six slender shafts, viewed across the row. | [yemen-3-barran.png](./yemen-3-barran.png) · [yemen-3-barran.md](./yemen-3-barran.md) |
| [<img src="./yemen-3-awam.png" alt="The oval enclosure" width="132">](./yemen-3-awam.png) | **The oval enclosure** · The overhead inset governs the oval and eight entrance piers. | [yemen-3-awam.png](./yemen-3-awam.png) · [yemen-3-awam.md](./yemen-3-awam.md) |
| [<img src="./yemen-3-sirwah.png" alt="The open bend" width="132">](./yemen-3-sirwah.png) | **The open bend** · Leave the U visibly open. | [yemen-3-sirwah.png](./yemen-3-sirwah.png) · [yemen-3-sirwah.md](./yemen-3-sirwah.md) |
| [<img src="./yemen-3-baraqish.png" alt="The tower ring" width="132">](./yemen-3-baraqish.png) | **The tower ring** · The tower ring rises above the courtyard roofs. | [yemen-3-baraqish.png](./yemen-3-baraqish.png) · [yemen-3-baraqish.md](./yemen-3-baraqish.md) |
| [<img src="./yemen-3-garden.png" alt="The divided channel" width="132">](./yemen-3-garden.png) | **The divided channel** · One fork, four palms. Reverse the intake across the wadi. | [yemen-3-garden.png](./yemen-3-garden.png) · [yemen-3-garden.md](./yemen-3-garden.md) |
| [<img src="./yemen-3-shaharah.png" alt="The high crossing" width="132">](./yemen-3-shaharah.png) | **The high crossing** · Carry the eye across one bright arch over open air. | [yemen-3-shaharah.png](./yemen-3-shaharah.png) · [yemen-3-shaharah.md](./yemen-3-shaharah.md) |
| [<img src="./yemen-3-sanaa.png" alt="The gypsum windows" width="132">](./yemen-3-sanaa.png) | **The gypsum windows** · Three red houses, four pale pairs of windows. | [yemen-3-sanaa.png](./yemen-3-sanaa.png) · [yemen-3-sanaa.md](./yemen-3-sanaa.md) |
| [<img src="./yemen-3-qana.png" alt="The incense landing" width="132">](./yemen-3-qana.png) | **The incense landing** · Look for the blue inlet between the quay and the dark rock. | [yemen-3-qana.png](./yemen-3-qana.png) · [yemen-3-qana.md](./yemen-3-qana.md) |

### Third group · towns, coast and travel

| Sheet | What to preserve | File pair |
| --- | --- | --- |
| [<img src="./yemen-3-shabwa.png" alt="The palace by the gate" width="132">](./yemen-3-shabwa.png) | **The palace by the gate** · Make the timber-framed palace highest beside the gate. | [yemen-3-shabwa.png](./yemen-3-shabwa.png) · [yemen-3-shabwa.md](./yemen-3-shabwa.md) |
| [<img src="./yemen-3-timna.png" alt="The market stone" width="132">](./yemen-3-timna.png) | **The market stone** · Two red awnings frame an unlettered market stone. | [yemen-3-timna.png](./yemen-3-timna.png) · [yemen-3-timna.md](./yemen-3-timna.md) |
| [<img src="./yemen-3-zabid.png" alt="The white courts" width="132">](./yemen-3-zabid.png) | **The white courts** · White wall around two quiet courts. | [yemen-3-zabid.png](./yemen-3-zabid.png) · [yemen-3-zabid.md](./yemen-3-zabid.md) |
| [<img src="./yemen-3-tihama.png" alt="The thatched yard" width="132">](./yemen-3-tihama.png) | **The thatched yard** · Three straw peaks break the flat coastal plain. | [yemen-3-tihama.png](./yemen-3-tihama.png) · [yemen-3-tihama.md](./yemen-3-tihama.md) |
| [<img src="./yemen-3-aden.png" alt="Crater and cisterns" width="132">](./yemen-3-aden.png) | **Crater and cisterns** · Three round pools descend through the dark rock. | [yemen-3-aden.png](./yemen-3-aden.png) · [yemen-3-aden.md](./yemen-3-aden.md) |
| [<img src="./yemen-3-doan.png" alt="Beneath the escarpment" width="132">](./yemen-3-doan.png) | **Beneath the escarpment** · Keep the cliff top empty and the houses at its foot. | [yemen-3-doan.png](./yemen-3-doan.png) · [yemen-3-doan.md](./yemen-3-doan.md) |
| [<img src="./yemen-3-incense.png" alt="The resin harvest" width="132">](./yemen-3-incense.png) | **The resin harvest** · Pale forked trunks and a large amber bowl. | [yemen-3-incense.png](./yemen-3-incense.png) · [yemen-3-incense.md](./yemen-3-incense.md) |
| [<img src="./yemen-3-caravan.png" alt="The rest at the well" width="132">](./yemen-3-caravan.png) | **The rest at the well** · Leave air between both necks and the well. | [yemen-3-caravan.png](./yemen-3-caravan.png) · [yemen-3-caravan.md](./yemen-3-caravan.md) |

### Shared pieces · five subjects on each sheet

| Sheet | What to preserve | File pair |
| --- | --- | --- |
| [<img src="./yemen-3-shared-homes.png" alt="Homes, settlements and fields" width="160">](./yemen-3-shared-homes.png) | **Homes, settlements and fields** · Courtyard house, ridge house, town, village, farm. | [yemen-3-shared-homes.png](./yemen-3-shared-homes.png) · [yemen-3-shared-homes.md](./yemen-3-shared-homes.md) |
| [<img src="./yemen-3-shared-trade.png" alt="Forts, trade and transport" width="160">](./yemen-3-shared-trade.png) | **Forts, trade and transport** · Gate fort, ridge fort, market stall, quarry, boat. | [yemen-3-shared-trade.png](./yemen-3-shared-trade.png) · [yemen-3-shared-trade.md](./yemen-3-shared-trade.md) |

## What fits at board scale

The [guide](../../CHATGPT-MAPS.md#shapes-that-work) suggests about 700,000 visible triangles for the full map. The notes propose 201,300 for one of every named sight. Two extra terrace instances, a second garden, a second thatched yard and a second resin harvest raise this to 242,000. A complete set of ten shared pieces adds 21,600.

For a planning example, six complete shared sets plus the distributed sights would use 371,600 triangles, leaving about 328,400 for land, water, scatter and other visible geometry. This is arithmetic on proposed limits. Actual mesh counts, draws, readability in the game, speed and fairness are unknown. Each shared asset should be instanced only where needed. Drop duplicate palms and small surface details before touching the dam silhouette.

## What is still open

- **Architecture.** The [dam](./yemen-3-dam.md) pairs matching gates for clarity. The [city](./yemen-3-marib.md) and [palace](./yemen-3-shabwa.md) have imagined upper storeys. The [bridge](./yemen-3-shaharah.md) sources disagree on date. [Aden’s cisterns](./yemen-3-aden.md) have an uncertain origin and are reduced to three circles.
- **Time and place.** This is a layered landscape. Later architecture, the [boat](./yemen-3-shared-trade.md) and the [thatched dwellings](./yemen-3-tihama.md) are visual references. The [harvest](./yemen-3-incense.md) and [well](./yemen-3-caravan.md) have no confirmed exact sites. The earlier sources file records uncertainties around Muza, Dathina and the sand regions.
- **Drawing limits.** These painted angles are guides for a sculptor. For Awam keep eight uprights even when one disappears. For Baraqish use 12 representative towers. For the small town use the four-roof plan. Maintain those counts when working from the other angles.
- **Integration.** The frame still needs precise repeat joins. The garden and existing scenery may compete for space. Check the capital and three key lands together before committing to the remaining density.

[![The frame study in petrol, alabaster, bronze and turquoise](./yemen-4-frame.png)](./yemen-4-frame.png)
