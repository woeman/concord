# Palmyra (Syria): the design everyone builds to

Map id `syr`, folder `maps/palmyra`. The player leads **Palmyra**. The idea is **siege**: a rich city on one spring, far out in the desert, fed by two roads. In AD 272 a Roman army crossed the sand to stand outside until it gave in.

**The look in one sentence:** gold columns at first light in a rose desert, one deep green oasis, black lava in the south, a slate-green river in the east, and silk colours wherever a caravan passes.

Will's standard: *exceptionally high quality*. Earlier models were sometimes sloppy; these must not be. Weighty, dignified, mythic, painterly. Never cartoony, blocky, toy-like or empty. Everything is shown **whole and lived in**, as in its own time, not as a ruin. Palmyra was badly damaged in 2015: show it with respect.

## Ground (seven kinds)
| Kind | Colours | Lands |
|---|---|---|
| oasis | deep green on rose earth `#2f5c2b #7da043` | Palmyra (round the city), Damascus |
| rose desert | `#c98a63 #ecc592` | Palmyra's rim, Sergiopolis, Thelsee, Heliaramia, Eastern Desert |
| gold ridge | folded limestone `#a8724a #dcae7a` | Danaba, Nazala, Oresa |
| steppe and barley | `#b59a4e #dcc57a` | Emesa, Epiphania, Apamea, Ebla, Beroea, Hierapolis, Balikh, Resaina, Nagar |
| river | green fields on dark silt `#5f7f3e #a7a457` | Barbalissos, Nicephorium, Zenobia, Circesium, Dura-Europos, Mari, Thannouris |
| coast | olive, green hills `#5d7f45 #93a866` | Laodicea, Antarados, Cyrrhus |
| black lava | `#35323a #6d636a` | Trachonitis, Bostra, Desert of Safa |

Light: a low sun just up in the east (right), slightly south; cool violet-blue shade; gold on the stone.

## How the board is seen
From the **south** (`-y` in Blender), about 45 to 50 degrees above, most of the time from far off: a sight is 60 to 140 pixels wide. So: one clear outline each, one strong colour each, big doors, big columns, people and animals about 2.5 times life. Then the player zooms in until a model fills half the screen, so surfaces, edges and small scenes must hold up close. Put the best side and the life on the south side. Leave nothing floating, and no thin things under .005 thick.
Models are placed unturned. They rest on ground that is flat under them and is coloured as in the table, so the edge of the base should slope away into it (`ground()` in stone.py).

## Rules for building a model
- Read `models/stone.py` (the shared pieces and surfaces), `models/make.py` (how to run), and `maps/iran/build/models/kit.py` (the core: `box`, `lathe`, `slab`, `prism`, `tube`, `mesh`, `hill`, `face`, `water`, `palm`, `at`). Good examples of how far to take it: `maps/yemen/build/models/*.py`.
- Each model is a function with no arguments that returns `(Model, picture size)`. It fills about -1..1 in its longest direction (never beyond 1.06), base at z = 0.
- Use the surfaces in `stone.surfaces`. If you need one more, make it in your own module with your own prefix. Don't edit `stone.py`, `make.py`, `kit.py` or anybody else's module; put your own helpers in your module.
- Triangles: hero models up to 26,000; other sights 7,000 to 13,000; pieces up to 2,500. Spend them on outline, columns and life, not on hidden faces.
- **Traps:** faces that point the wrong way vanish in the game (the preview leaves them out too, so a hole in the preview is a hole in the game). Two flat faces in one plane bake black or flicker: keep .004 between them. Thin parts collapse. A box's texture scale `k` is the size of one repeat: pick it so that blocks read.
- Work: write one model, run `THREADS=1 python3 make.py <your out folder> name --draft`, **open the picture and look hard at it**, fix it, repeat. Expect three or four rounds for each. Judge it against the photograph in your head of the real place and against the best strategy games: proportion, rhythm, depth, a clear subject, life. Then bake without `--draft`. The last picture you look at must be the final bake.
- Final files stay in your out folder; say where. Don't use git. Don't touch the browser or servers. Keep to your own threads (`THREADS=1`), because six of you share four processors, and run one bake at a time.
- No writing, readable inscriptions, crosses, crescents, mosques or churches as subjects, no gods as figures in close-up. No ruins, no corpses.

Report at the end, in under 250 words: each model's name, triangles, what it shows, what is a guess, any ornament that should move in the game with its place in the model's own coordinates (water wheel axle and size, smoke, flags, water), and what you are least happy with.

## The sights
Scale in brackets is half the width in board cells, so you know how important it is.

**hero.py** (Palmyra, all four stand within one land, and together they are the city; same stone, same sun, same scale of column)
- `colonnade` (10.2, the centrepiece): the Great Colonnade running west to east across the model with its slight bend, honey columns with statue brackets in double rows, paved street, shops behind; the three-bay monumental arch at the **east (right) end**, tetrapylon at the bend, the theatre opening off the south side, the walled agora, Baalshamin's small temple to the north, packed gold courtyard houses filling the city, the stretch of city wall and a gate at the west. It may be wider than deep (about 2 by 1.15). Leave the far east end open, where `bel` begins.
- `bel` (5.8): the temple of Bel in its huge square court: raised temple with its tall columns (gilded bronze capitals are on record), its unusual side door, stepped battlement crown, flat terrace roof behind them; double porticoes round the court, grand entrance on the west (left) side, altar, pool.
- `tombs` (3.5): three or four tall tower tombs of gold stone on a rocky rise, one of them open and richly decorated, a low temple-tomb beside them.
- `oasis` (5.4): the spring of Efqa coming out of its cave in blue-green water, a stone basin and steps, channels splitting into garden plots, dense date palms with pomegranates and olives under them, mud garden walls, people drawing water. This is what the siege is about: make it look worth holding.

**euphrates.py**
- `camp` (6.0, used twice; the other half of the siege): a Roman siege camp: ditch and palisaded bank with rounded corners and four gates, straight streets of leather tents, the red-and-gold command tent and standards in the middle, horse lines, water carts and a row of great water jars and skins (they had to carry every drop), bolt throwers on wooden towers facing **north** (+y, towards the city).
- `dura` (5.5): Dura-Europos on its cliff above the river (the river is on the **east**, right side): long straight wall with towers on the **west** side and the great gate, a tight grid of flat-roofed houses with painted rooms open to view, the citadel on the cliff edge, and against the west wall a siege ramp with a tower (the Persian siege of about AD 256).
- `halabiye` (4.9): Zenobia's fortress: a triangle of pale gypsum walls and towers climbing from the river (**north** side is the river) up to a citadel on a hill at the southern... put the peak where it reads best from the south.
- `mari` (4.8): the mud-brick palace of Mari about 1800 BC: many courts, one with painted walls and a palm, a stepped temple tower, a harbour canal.
- `rusafa` (4.9): Sergiopolis: glittering white gypsum walls in a red-gold steppe, the richly carved triple north gate (show it turned to the south so it is seen), huge vaulted cisterns. No church as the subject.
- `circesium` (4.0): a square Roman river fort where two rivers meet, boats and a quay on the left side.
- `raqqa` (4.2): the horseshoe wall of Nicephorium, baked brick, its decorated Baghdad Gate, glass furnaces glowing and smoking.
- `caravan` (3.9): Palmyra's caravan resting and moving: loaded camels with silk bales in strong colours, a well, awnings, merchants, a mounted archer as guard.

**west.py**
- `emesa` (5.2): Emesa: a city on and round a high flat-topped mound, a big sun temple with a gilded pediment on the mound, market streets and gardens below, a stretch of the lake dam.
- `hama` (4.4): the great wooden water wheels of the Orontes, two or three big ones in their stone triangles lifting water to a stone aqueduct on arches, river, gardens. The river is on the **left**. Build each wheel as a separate model function if you can: `hama` without the wheels and `wheel` (one wheel, axle along x at the origin, radius about 1) so that they can turn in the game.
- `apamea` (4.9): Apamea's long colonnade with twisted flutes on a plateau above a green valley, a gate tower, and war elephants' stables or a few elephants at drill (the Seleucid army kept them there).
- `laodicea` (4.3): a white harbour town with a four-way arch, a round basin harbour with ships, open sea on the **left (west)**, vineyards on terraces behind.
- `antarados` (4.0): a walled Phoenician island-style harbour (Arwad and its mainland town) with huge sea walls, dyers' vats with purple cloth drying, ships. Sea on the **left**.
- `beroea` (4.8): Aleppo's great citadel mound: steep stone-faced cone, ring wall, high entrance bridge and gate tower, a tight stone town below with khans and covered market domes.
- `damascus` (5.6): a walled garden city in an oasis: Straight Street with its columns and arch, courtyards with fountains, a great temple precinct, the Barada in several channels, walnut, apricot and poplar orchards all round.
- `bostra` (5.2): the black basalt theatre with its pale columned stage building complete, basalt streets and a nymphaeum, red soil and vineyards.

**country.py**
- `ebla` (4.6): the great mound with its earth rampart and gates, the palace court with its archive room of clay tablets open to view.
- `cyrrhus` (4.0): a humped Roman bridge over a green stream, a hillside theatre, oaks.
- `hierapolis` (4.6): the sacred lake with an altar out in the middle, a columned portico round it, doves, and sacred fish.
- `beehives` (4.4): a village of tall pale mud beehive houses, courtyards, sheep, a well, barley.
- `springs` (4.2): many blue springs rising into one pool that starts a river (flows out to the **right**), reeds, a small mill, gazelles or cattle.
- `nagar` (4.8): a huge bare tell with the eye temple on top (white and blue and gold bands), fields of barley round it, donkeys being bred (its famous export).
- `station` (4.4): a desert road fort with its well, road with milestones, camels resting, signal tower with a fire basket.
- `quarry` (4.0): gold-stone quarry: cut benches, half-freed columns, ox sledges, cranes.
- `trachon` (4.5): a black lava village: basalt houses with stone roof beams and stone doors, lava tongues round it, goats, grape arbours.
- `safa` (5.6): a dead black and rust volcano with a clean crater, lava field, stone sheepfolds and rock carvings of camels and lions, a green hollow after rain.
- `tents` (4.2): a camp of black goat-hair tents, long and low, striped dividers open to the front, camels, a hunting falconer, a fire.

**pieces.py** (small, used all over the board beside the number tiles, often several at once)
`house1` `house2` (gold stone town house; mud-brick court house), `town`, `village`, `farm` (courtyard farm with a strip of barley and palms), `castle1` `castle2` (square Roman towered fort; round-towered gate fort; these mark strong places, so give them presence and height), `market` (stall with silk awnings), `mine` (stone quarry), `boat` (Euphrates river boat with a square sail).
