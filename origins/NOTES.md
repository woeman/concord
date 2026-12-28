# Champions and origins Concord adds to Agora

Agora on its own page is not touched. `play/door.js` adds these files only to Agora windows that Concord opens, and for now only in a browser where someone has turned them on at `origins/index.html`. To give them to everyone, make `heads()` in `play/door.js` return true.

- `playable.js`: who is added, the Headwaters, and which three lands each match opens. It must load before Agora's rules, which count the playable creatures once.
- `sim.js`, `spring.js`: Agora's fight with the Headwaters' bonus added. The page's import map hands `sim.js` out in place of Agora's own.
- `agora.mjs`: spells, fighting styles, voices, cards, icons, the crest, and how each figure stands on its square. `solids.js`: basalt, teeth, feathers and stones for their moves. `early.js`: sends requests for models and voices to this folder.
- `champions/`, `models/`, `sounds/`, `art/`: one set a champion. `forge/`: how they were made.
- `DESIGN.md`: the plan for six origins and the numbers. `trial/`: how to repeat the simulated matches. Nothing in `trial/` or `forge/` reaches the game.

Shahmaran's numbers, words, picture and still figure are Agora's own. The other five were drawn and modelled in Meshy (220 credits, approved by Will), then rigged and repainted here. If Agora ever finishes one of them itself, Agora's version wins.

Each has one figure at every star, with metal trim at two and three, like Agora's African and Norse champions. Agora's other Middle East champions have three separate figures.

## Agora's own champions, carved again

Kusarikku was the first (28 Dec 2026), then Humbaba (he was too dark to make out) and the Karkadann (small). Our own Tepegöz (plain) had a second pass the same day. Each follows its own card paintings.

- `ranks/nocturne/{kusarikku,humbaba,karkadann}-1..3.glb` stand in for Agora's files of the same names (`early.js`, the list `again`). The skeleton's names and turns and all 13 clips are Agora's, so timing and reach still hold; only the joints' places moved with the new bodies. Numbers and card paintings are Agora's. Agora keeps the Karkadann's first star at `models/karkadann.glb`, so `early.js` has a line for it.
- `champions/kusarikku.js` holds his new charge. Only what it names replaces Agora's. The gateposts rising from the ground are Concord's invention.
- `forge/flesh/` makes the living figures (second pass, after Will asked for "more refined and realistic"). `human.py` and `body.py` shape a man from MakeHuman's base mesh and controls, which are public domain (CC0 1.0; taken from the PyPI package `anny` 0.6.2, folder `data/mpfb2`, linked here as `mh`). `flesh.py` poses him on Agora's skeleton. `kit.py` is shared by every figure: painted skin, strands of hair on cut-out cards (`atlas`, `cards`), cloth hung by Blender's own simulation (`drape`), tubes, bands. `bull.py STAR` is Kusarikku, `build.mjs` packs any of them, `go.sh WHO STAR` does it all and takes pictures. No credits.
- `giant.py` puts a human body on any two-legged skeleton of Agora's. `sculpt.py` carves smooth solids, meshes and unwraps them. `wear.py` has bands, discs, woven cloth and kilts. `cedar.py` and `cedarhead.py` are Humbaba; his coiled face follows the clay Humbaba masks as well as his cards. `karkbody.py`, `kark.py` and `karkarmour.py` are the Karkadann: `GROW=1.2` makes the whole beast a fifth larger about its own feet, with Agora's skeleton inside.
- `tep.py` keeps Tepegöz's own body (the model at commit 0364057, unpacked to `bull/tep.glb`, its pictures by `bull/pictures.py`) and gives him the larger eye, beard, fleece, skin and gear. Parts named `at2` and `at3` are worn from that star on (`agora.mjs`, in `swap`). The arrows and fleece are from the tale and his card; the ram's skull and horned crown are Concord's invention.
- `forge/bull/`: `plain.mjs` unpacks Agora's figures (`p1..3.glb`), `base.py` finds the joints of the legs, `dump.py` reads a glb, `shot.py` takes close pictures.
- Traps: Agora makes any see-through material skip the depth buffer, so hair must be cut out (MASK), never blended. A material's second word decides its finish: `hide` is matt, `metal` is polished, `silk` keeps its own values (used for eyes, horn, leather, cloth). Keep each star near 24 MB of pictures (`tests/speed/weigh.mjs`).

A match saved before they joined keeps the three lands it began with. Tested both ways.

Known and left: the console prints a harmless warning about a missing emblem path each time the trait list is drawn; the emblem is put in straight after.

Not checked: Safari, a person playing, matches 2 to 6 in a real page (they are locked; the simulated matches cover them), and how the voices sound to a person.
