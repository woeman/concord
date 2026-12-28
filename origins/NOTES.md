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

- `ranks/nocturne/{kusarikku,humbaba,karkadann}-1..3.glb` stand in for Agora's files of the same names (`early.js`, the list `again`). The skeleton's names and turns and all 13 clips are Agora's, so timing and reach still hold; only the joints' places moved with the new bodies. Numbers and card paintings are Agora's. Agora keeps the Karkadann's first star at `models/karkadann.glb`, and so do we.
- `champions/kusarikku.js` holds his new charge. Only what it names replaces Agora's. The gateposts rising from the ground are Concord's invention.
- `forge/flesh/` makes the living figures (second pass, after Will asked for "more refined and realistic"). `human.py` and `body.py` shape a man from MakeHuman's base mesh and controls, which are public domain (CC0 1.0; taken from the PyPI package `anny` 0.6.2, folder `data/mpfb2`, linked here as `mh`). `flesh.py` poses him on Agora's skeleton. `kit.py` is shared by every figure: painted skin, strands of hair on cut-out cards (`atlas`, `cards`), cloth hung by Blender's own simulation (`drape`), tubes, bands. `bull.py STAR` is Kusarikku, `build.mjs` packs any of them, `go.sh WHO STAR` does it all and takes pictures. No credits.
- `giant.py` puts a human body on any two-legged skeleton of Agora's. `sculpt.py` carves smooth solids, meshes and unwraps them. `wear.py` has bands, discs, woven cloth and kilts. `cedar.py` and `cedarhead.py` are Humbaba; his coiled face follows the clay Humbaba masks as well as his cards. `karkbody.py`, `kark.py` and `karkarmour.py` are the Karkadann: `GROW=1.2` makes the whole beast a fifth larger about its own feet, with Agora's skeleton inside.
- `tep.py` keeps Tepegöz's own body (the model at commit 0364057, unpacked to `bull/tep.glb`, its pictures by `bull/pictures.py`) and gives him the larger eye, beard, fleece, skin and gear. Parts named `at2` and `at3` are worn from that star on (`agora.mjs`, in `swap`). The arrows and fleece are from the tale and his card; the ram's skull and horned crown are Concord's invention.
- `forge/bull/`: `plain.mjs` unpacks Agora's figures (`p1..3.glb`), `base.py` finds the joints of the legs, `dump.py` reads a glb, `shot.py` takes close pictures.
- Traps: Agora makes any see-through material skip the depth buffer, so hair must be cut out (MASK), never blended. A material's second word decides its finish: `hide` is matt, `metal` is polished, `silk` keeps its own values (used for eyes, horn, leather, cloth). Keep each star near 24 MB of pictures (`tests/speed/weigh.mjs`).

A match saved before they joined keeps the three lands it began with. Tested both ways.

Known and left: the console prints a harmless warning about a missing emblem path each time the trait list is drawn; the emblem is put in straight after.

Not checked: Safari, a person playing, matches 2 to 6 in a real page (they are locked; the simulated matches cover them), and how the voices sound to a person.

### The Simurgh and Girtablilu (28 Dec 2026)

Both stand in for Agora's files of the same names (`again` in `early.js` and `agora.mjs`), behind the same switch. Numbers, voices, spells and card paintings are Agora's. No credits, no outside models.

- Simurgh, `forge/simurgh/`: `python3 body.py STAR plain.glb out.glb`. Agora's skeleton, lifted 24 to 34 degrees in the air, with new clips on the ground: the feet are planted by inverse kinematics, and the train lies low and wide at rest because the player looks from above. It rises as a fan only in the display. `stance.settle` in `champions/simurgh.js` gives a longer fade between standing and flying.
- Girtablilu, `forge/girtablilu/body.py STAR plain.glb out.glb`. The man, scorpion, legs, tail and claws are Agora's; the crown, horns, hair, beard and armour are new, from his cards. Run the Simurgh's `body.py` first: it draws the feather and hair sheet (`/tmp/hair.png`) that he uses too. `dress` in `champions/girtablilu.js` moves Agora's star 3 glow up to his larger head.
- Then `node forge/pack.mjs plain.glb out.glb`. The plain files are Agora's own, unpacked (`forge/bull/plain.mjs` shows how).
- Traps: Agora's vertices for Girtablilu are not in bind space (`space()` maps them). Feather faces wound the wrong way sink into the wing, so vertex normals are used. All gold shares one material, because bronze turns green where its picture has patina.
- Weight: 77,000 to 103,000 triangles, 4 to 7 pieces, 11 MB of pictures in memory for the Simurgh (Agora's: 15) and 20 to 21 for Girtablilu (Agora's: 10 to 12). Not timed on a real graphics card.
- Agora's flat stand-in pictures of both still show for a moment while the figures load.
- When the switch is opened to everyone, run `tools/ahead.mjs` again: `shell/ahead.json` still fetches Agora's own Girtablilu early, which would then go unused.

### Sample champions, made from nothing (28 Dec 2026)

The first is the Watcher at the King's Gate (Hittites). Nothing in the game shows him: he waits behind a switch of his own, `localStorage['concord.samples'] = '1'`, read by `playable.js` and by `heads()` in `play/door.js`. With it off, Agora loads exactly what it did before.

- See him at `origins/samples.html`: three stars side by side, every movement, and a real fight. It works without the switch.
- `forge/maker/` builds him. From a work folder that holds the pictures: `KEEP=1 python watcher.py STAR`, then `node build.mjs wSTAR wSTAR.glb Watcher`. `person.py` makes a body and its own skeleton (MakeHuman, CC0), `skin.py` the skin and face, `gear.py` plates, scales, horns and weaving, `move.py` keyed poses with springs for cloth, hair and plume. `watcher_armour.py` is worn from two stars, `watcher_moves.py` is how he moves.
- The second is the Lion of the Tombs (Nabataeans, id `tomblion`, `samples.html?of=tomblion`), behind the same switch. `beast.py` is a lion's body and four-legged skeleton, carved from formulas, and can be bent into other big cats. `lion.py STAR` carves and paints him (sandstone beds, the cliff he is still part of, mane, wings, collar, tomb front), `prowl.py` places four paws on the ground, `lion_moves.py STAR` is how he moves, `lion_cards.py` his stand-in cards. Delete `/tmp/lion-body.pkl` after changing `beast.py`. `QUICK=1` leaves out the soft shading; never build the final one with it.
- `samples.html` uses Agora's night court. In its day court Agora draws none of a champion's own strikes or spells, so a spell looks missing there (`&light=day` shows it).
- To look: `peek.py` and `strip.py` (still and strip in Blender), `portrait.py` (a finished picture), `court.mjs` (moments on Agora's own board), `film.mjs` (every frame of it). The last two step the page's clock by hand, so a slow machine shows the same frames.
- START WITH `forge/maker/GUIDE.md`: the bar, the limits and the steps for every champion built this way.
- `forms.js` stands in for Agora's `rank-forms.js`, so a champion can have a different figure for each star. `flesh/kit.py` now checks sizes in `put()`.
- Metal is packed at 42% metallic: Agora's courts have almost nothing to reflect, and pure metal goes black there.
- Second pass, from his full-size painting: chunkier body, dark engraved bronze, round horned helmets, carved gate stones (`watcher_gate.py`), lion-headed axe. Weight, one to three stars: 70,000, 85,000 and 100,000 triangles; 17, 20 and 24 MB of pictures.
- The Lion: 68,000, 127,000 and 133,000 triangles; 26, 30 and 33 MB of pictures. His voice is the Manticore's, his cards are pictures of the figure, and he stands with Arabia until the Nabataeans have a land. His size and the length of his wings are set in `stance`.
- Stand-ins for the Watcher: his sounds are Ullikummi's, he belongs to the Headwaters until the Hittites have a land, and his spell strikes without its two-second taunt.
- Serpents: `forge/maker/serpent.py` is a body with no legs: a coil laid along a line, a neck, a tiling picture of scales, and `Slither`, which moves it. Illuyanka (Hittites, id `illuyanka`, `samples.html?of=illuyanka`) is the first. From a work folder: `python draft.py illuyanka il 420 VIEWS` for quick looks, `python full.py illuyanka il illuyanka Illuyanka` for the finished build of all three stars, `python paintcards.py id painting.jpg CROPS` for cards cut from a painting. His voice is his own (`forge/voices/illuyanka.py`; each new voice can be a file there). He stands with the Headwaters until the Hittites have a land. Weight: 39,000, 57,000 and 58,000 triangles; 11, 17 and 17 MB of pictures.
- The Baaras Root (Moab, id `baaras`, `samples.html?of=baaras`) is grown, not armoured. `grown.py` is for anything made of roots, cords or snakes: a joint list with weights (`Bones`), roots wound round a limb (`wind`), and a mesh unwrapped and painted by a function (`bake`). `baaras.py STAR` reads `baaras_1/2/3.py`; `baaras_moves.py STAR` moves it. At three stars it is a tree that drags itself on two hands of root. Weight: 54,000, 85,000 and 99,000 triangles; 12, 20 and 24 MB of pictures. Stand-ins: Ullikummi's voice, and Arabia until Moab has a land. `solids.js` has a new piece, `sprout`, one bent root.
- Trap: Agora adds a gold rim to every surface of a three-star champion that turns from the eye (`rankMetal`), so leaves lit from one shared direction go pale. Give a leaf two sides, each with its own normal (`two:False` in its texture's entry, and both faces in the mesh).
- The Bull of Heaven (Sumer, id `gugalanna`): `cattle.py` is a bull's body and skeleton that can be bent into other cattle, `cowhide.py` his hide, hair, curls, horns, straps and engraved pictures, `bull.py STAR` builds him, `cattle_moves.py` and `bull_moves.py STAR` move him. `KEEP=1` reuses the painted hide (leave it out after changing body or paint). Weight at one to three stars: 61,000, 71,000 and 78,000 triangles; 15, 19 and 17 MB of pictures. His cards are Will's painting. Stand-ins: his voice is Agora's buffalo, and he stands with Mesopotamia until Sumer has a land. `shape.mjs` is the black silhouette test for any champion.
- The Sea-horse of Byblos (Phoenicia, id `seahorse`, `samples.html?of=seahorse`), from his painting. `horse.py` is a horse's head, neck and forelegs on a fish's tail, carved from formulas along one line, with his own skeleton: a horse or another sea-beast can start from it. `seahorse.py STAR` carves and paints him, `seahorse_gear.py` is the bronze strap (two stars) and the painted ship's prow (three), `seahorse_moves.py STAR` is how he moves: at three stars he rears on his tail, and the tail is lifted wherever it would go through the floor. 50,000, 70,000 and 85,000 triangles; 16, 20 and 22 MB of pictures; 9, 10 and 12 pieces.
- Stand-ins for the Sea-horse: his voice is the Vishap's, and he lives in the Headwaters until Phoenicia has a land. His cards and icon are cut from his painting. Because he is winged, Agora flies him about in a fight, as it does all its winged champions.

## Finished champions in the live game (28 December 2026)

`finished.js` is the list. `newcomers.js` adds them before Agora's rules load and draws each match's twenty; `newcomers.mjs` brings figures, voices, cards and moves. No switch. They sit beside `again.js` and must never be loaded with `early.js` and `agora.mjs`, or figures are sized twice. `forge/maker/gate.mjs` is the check, `forge/maker/tolive.sh` copies only what is finished, `forge/maker/door.patch` is the change to `play/door.js`.

- 960 Saga matches each way (`trial/newcomers.mjs`): 33% won without them, 34% with six. Three-star champions 18 and 16 in 100 matches. Without a draw, all fifteen at once would leave fewer than 1.
- Six three-star champions close up in the court: 349,000 faces and 290 MB of pictures with five new ones, against 344,000 and 272 MB for six of Agora's own. Counted, not timed on a real graphics card.
- A match saved before a champion arrived opens as it was, without them.
- The Incense Serpents (Sheba, id `incense`, `samples.html?of=incense`), `forge/maker/incense.py` and `incense_moves.py`: one serpent on a twig, three in a frankincense tree, seven round a burning altar. All share one near-white picture of scales, one head and one sheet of wings, and take their colours from the corners, so more serpents cost little. Only `hips` can travel in a clip, so whatever they wind round hangs from it, and each length of coil slides by turning about what it is wound on. In death the fire is turned upside down into the altar. They stand with Arabia until Sheba has a land. Weight: 24,000, 59,000 and 76,000 triangles; 12, 18 and 20 MB of pictures; 90 joints at three stars.
- The Gallu (Sumer, id `gallu`) and Asag (Sumer, id `asag`) follow their paintings; both pass `gate.mjs`. `clay.py` is wet clay that cracks, for any clay figure. `gallu.py STAR` is one man at one and two stars, `gallu_four.py` is the four who share a cloak at three.
- Asag is stones: `asag.py STAR` carves ten boulders once, paints them on one sheet, and sets them down hundreds of times over a hidden core, each stiff on one bone so that stones slide past each other and never stretch. `asag_pile.py` is one and two stars, `asag_cliff.py` the crag with five mouths. `asag_moves.py` plants four or three legs, opens the mouths, and turns the ring of stones: they and the small stone children hang on pivots at their own middle or feet, because only the hips may travel.
- Asag has no steam at rest, as he has in the painting; it comes with his strikes, spell and fall.
