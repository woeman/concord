# Iran for Vassalia: notes for the lead

**State: second pass, 27 December.** Will said the first version was looking great, then asked for a higher standard: its own colours, its own land and no sloppy models. This version replaces every 3D model and repaints the land.

## Open it
- `maps/iran/index.html` goes straight into a quick game of Iran. Add `?watch=irn` to see it play itself, or `?menu` for the full menu with Iran among the maps.
- It reads the game from `../../../Anatolia/play/`, so it needs Vassalia's folder beside `concord` (as on GitHub Pages, or with `node tools/serve.mjs`). If the folder is missing it says so in plain words.
- Saves are kept under `concord.iran.` plus the game's own key. The real game's saves are never read or written.
- To read the live match from another page on the same site: `win.eval('S')`. `S.over` is set when it ends, and `S.map` is `irn`.
- To add Iran some other way: load `map.js` after `js/roster.js`, and `look.js` after `js/easy-rules.js` and before `js/easy.js`. `look.js` finds its own `ui/` folder.

## The pairing: The Sun Court (Saga match 4)
Agora's Sun Court is a morning court where the law is whatever passes. Persia ran the ancient world's best known empire of governors, courts, tax districts and royal roads, so the Achaemenids and Darius sit well beside it, and a law passed there can arrive here by royal messenger.
The weak point: the court in Agora is Hammurabi's, and he was Babylonian, so Iraq is the literal match. Iraq already carries matches 1, 5 and 6, and Iran gives this one a place of its own. The design thread chose the same pairing.
Length: 8 rounds. Nobody has timed a person playing it yet, so whether it matches a Saga match (60 health) is still a guess.

## Is it fair?
`node tests/iran/balance.mjs`, 4,000 bot games of each kind, 27 December 2026.

| House | Normal game, even share 25% | Quick game, following the hints |
|---|---|---|
| Achaemenids | 29% | 51% |
| Safavids | 27% | 35% |
| Elamites | 29% | 51% |
| Medes | 20% | 49% |
| Parthians | 20% | 63% |
| Ilkhanids | 22% | 82% |
| Afsharids | 22% | 67% |
| Saffarids | 29% | 60% |

- The strongest house wins 1.17 times its share. On a shorter run of the same test, Vassalia's own Iraq scored 1.50 and Pakistan 1.25.
- The quick game always seats you as the first house, the Achaemenids, so that player wins about half the time. The other rows only matter if the lead lets the player choose: Ilkhanids are easy there and Safavids are hard.

## Choices made
- **Borders** come from OpenStreetMap by way of geoBoundaries. Natural Earth was tried first, but it still has Tabas in Yazd, and Ferdows, Boshruyeh and Sarayan in Razavi Khorasan. All four are in South Khorasan now. The 31 provinces were checked against statoids.com and the 2016 census.
- **Seven regions** (such as The Zagros and Central Plateau) are plain descriptions for scoring, not official divisions.
- **Key provinces:** Tehran, Yazd and Hormozgan. Qeshm is kept, smaller islands are dropped, and Lake Urmia is water.
- **Persian Gulf** is the only name used for that water.
- **Sights:** no holy shrine is used as a game piece. Zoroaster appears by name and with a flame, never a face.
- **Models:** 35 landmarks and 10 town pieces, all sculpted in code for this map and modelled on the real places, not taken from anyone's files. They were shaped from general knowledge, not measured drawings, so proportions are close rather than exact, and Si-o-se-pol has 17 arches where the real bridge has 33. Nothing was bought and no Meshy credits were spent. They replace the block landmarks and the houses borrowed from Iraq and Pakistan.
- **Susa** and Chogha Zanbil stand in Khuzestan, because match 4 is played as the Elamites. The bronze horns on Susa's temple follow the Assyrian carving of its fall. Its ground plan is a guess.
- **Land colours:** apricot desert, saffron steppe, rose-brown mountains, white salt and a deep green Caspian shore. The colours are swapped in only while Iran is on the table, so other maps keep theirs.
- **Neighbouring land** now runs further out (a wider margin in `settings.json`). Every province, border and product is the same as before, so the fairness figures stand.
- **Darius** is first treasurer, so the quick game no longer seats Adam Smith beside Cyrus.
- **Frames and buttons** are drawn for Iran: lustre star-and-cross tiles, hanging niches, the arcade of the Si-o-se-pol bridge, and the Gonbad-e Qabus tower on the parapet.

## Credits to show on the public page
- Province borders © OpenStreetMap contributors, by way of geoBoundaries (gbOpen), under the Open Database License 1.0. The map grid in `map.js` is offered under the same licence.
- Coasts and neighbours: Natural Earth, public domain.
- Frames are made with Vassalia's own drawing tools. Lettering is El Messiri (Open Font License), which the game already ships.
- Animals and figures are free community models from Meshy, all marked CC0, so credit is a courtesy. No credits were spent. We changed their size and tint: [winged bull](https://www.meshy.ai/posts/019fefef-2202-72e7-a14c-901345b7d9db) by painterhani, [armoured rider](https://www.meshy.ai/posts/019be83b-55f9-782c-976f-b6a5dabfb8f5) by Daneryx, [leopard](https://www.meshy.ai/posts/01995e41-66cf-7902-8fdf-2e3d560ef787) by Tditom, [goat](https://www.meshy.ai/posts/01a0917a-ad83-71c8-8ed1-aaf5a111a739) by aromo1606, [caravan camel](https://www.meshy.ai/posts/01a1f9f1-b31a-7507-9aee-9827f07387b8) by Drift Lab 60. `build/models/guests.py` packs them.
- Every building, mountain, field and boat was made for this map by the scripts in `build/models`.

## Rebuild it
1. `maps/iran/build/grid.py` with `settings.json` turns the borders into a grid. Download these first, as they are not in the repo: geoBoundaries `IRN ADM1 simplified`, and Natural Earth 10m countries and lakes.
2. `make.mjs` joins the grid to `words.mjs`, which holds every name, product and biography, and writes `map.js`. Change `words.mjs`, never `map.js`.
3. `ui.mjs` with `ui-design.mjs` draws `ui/`, and `statue.mjs` draws the tower.
4. `build/models/make.py` sculpts the 3D models. It needs `pip install bpy pillow numpy`, about 25 seconds a model, and no graphics card. `python make.py out all --look pictures` bakes them and photographs each one. Then `python slim.py out ../../models` shrinks and zips them. `monuments.py` and `country.py` hold the shapes, `textures.py` draws the brick, tile, rock and leaves, and `kit.py` is the tool itself.
5. `node tests/iran/check.mjs` and `node tests/iran/balance.mjs`.

## Not fully checked
- Checked against sources: the UNESCO sites, the dates given for Persepolis, Khosrow I, Surena, the Persian Gate, Khayyam, Nader Shah, Amir Kabir and the Saffarids, and the main products.
- From search result titles only: South Khorasan barberries, Ardabil honey and potatoes, Qom silk rugs.
- From general knowledge: the other biographies and the smaller details on the event cards. "A Bad Year for Silkworms" is an illustration, not a recorded year.
- Speed on a real graphics card. The cloud browser draws 3D in software, so it is slow there and says nothing about a laptop.

## Art wanted
Everything below has drawn art standing in, so nothing looks broken. Sizes match Vassalia's own.

| File | Size | Picture |
|---|---|---|
| `irn-cover.webp` | 1200 × 900 | The terrace of Persepolis at dusk, lamps lit, snow on the far range |
| `irn-title.webp`, `irn-victory.webp`, `irn-defeat.webp` | 1920 × 1080 | Isfahan's great square at first light; a royal procession on the stairs at Persepolis; a caravanserai in a dust storm |
| `irn0-scene.webp` to `irn7-scene.webp` | 1920 × 1080, plus 1024 wide | One for each house: Persepolis, Isfahan, Chogha Zanbil, Hegmataneh, Parthian horse archers, Soltaniyeh, Nader's camp at Mashhad, a coppersmith's forge in Sistan |
| `irn0-crest.webp` to `irn7-crest.webp` | 512 × 512, clear background | The eight crests |
| Portraits | 512 × 512 | Cyrus, Darius, Khosrow I, Kaveh, Shah Abbas I, Surena, Nader Shah, Ariobarzanes, Rashid al-Din, Amir Kabir, Al-Karaji, Nizam al-Mulk, Ferdowsi, Saadi. Not Zoroaster: keep the flame |

Music: it borrows Vassalia's Turkish and Iraqi tracks. A santur and ney set of its own would suit it.
