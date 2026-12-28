# Building a champion from its painting

For every thread building champions beside "Build sample champions in Blender". First version, 28 Dec 2026. The Watcher (`watcher.py`) is the worked example for a person, the Lion of the Tombs (`lion.py`) for a beast.

## The bar

Will, 28 Dec: "nice, juicy, fat, thickened up, matching the standard that TFT has set", and "as long as it doesn't make the game lag". It means TFT's level of finish. The designs are our own, and the painting decides them.

- The painting is `/mnt/project-files/champions/<name>/three-stars.jpg`: one star on the left, three on the right. Crop it and look closely before you start, and put your model beside it at the end.
- Shape first. A player sees a figure about 100 pixels tall, from above. It must be known by its outline alone.
- Fat shapes. The Watcher's numbers: head 1.26 times life, hands 1.38, feet 1.22, limbs 14 to 18 mm thicker all round (`Person(..., thick=)`), weapons 1.4, metal edging 1.4 (`Smith(FG, B, 1.4)`), horns 1.2, plates 54 mm wide. Few big scales, locks and folds, never many thin ones. Beasts: thick legs, big paws, a big head, a deep chest.
- Three stars, three outlines. Each star must add or change something that shows in a black silhouette: horns, plume, cloak, wings, a larger weapon, something on the back. Colour alone does not count.
- Rich up close. Engraving, weave, cracks and pores belong in the pictures (normal maps), not in faces.
- Darker than you think. Agora's courts are bright, and pale things wash out. Paint gold about (190,130,58), cloth no paler than (206,174,124), skin about (160,102,66), then look at it on the board.

## The limits (hard)

| | One star | Two | Three |
|---|---|---|---|
| Faces | 70,000 | 85,000 | 100,000 |
| Pictures in memory | 18 MB | 20 MB | 24 MB |
| Pieces (materials) | 10 | 12 | 14 |
| Bones | 95 | 95 | 95 |
| File | 3.5 MB | 3.5 MB | 3.5 MB |

`node build.mjs tag out.glb Name 100000` trims a figure to that many faces, sparing the face, and prints all of these. Do not build far over the limit and rely on it: up to half as much again trims well, more than that shows.
Picture sizes that are enough: body 768, head 576, a large cloth 640 to 768, small tiling stuffs 256 to 512, normal maps half to two thirds of the colour.

## Setting up

    python3 -m venv ~/bv && ~/bv/bin/pip install bpy numpy scipy scikit-image xatlas fast_simplification pillow
    ~/bv/bin/pip install --no-deps anny==0.6.2          # MakeHuman's body, CC0. Only for people
    ln -s ~/bv/lib/python3*/site-packages/anny/data/mpfb2 origins/forge/flesh/mh      # do NOT commit this link
    mkdir -p /root/work/nm && cd /root/work/nm && npm i @gltf-transform/core @gltf-transform/extensions @gltf-transform/functions meshoptimizer sharp three
    node tools/serve.mjs 8100       # from the concord folder, with Agora and Anatolia beside it

Build in a work folder outside the repository (`~/w`): every script writes its pieces where it is run.

## The steps

1. `python <name>.py STAR` shapes the figure (about a minute a star; run the three side by side).
2. `python <name>_moves.py STAR` writes the movements: idle, walk, attack, attack2 to 4, cast, hit, hit2, death, salute, display, taunt, watch. All 14 must exist.
3. `node build.mjs tag tag.glb Name FACES` packs it. Copy to `origins/models/<id>.glb`, `origins/ranks/<id>-2.glb` and `-3.glb`.
4. `origins/champions/<id>.js`: its strikes, spell, hit, death and data. Copy the nearest one. Then add the id once to each list: the import and `samples` in `playable.js`, both sets in `early.js`. One line each, so branches join easily. It stays behind `concord.samples`.
5. Cards: crop the painting to 512 by 512 for `art/<id>-1.jpg` to `-3.jpg`, face in the upper half.

Tools by body: `person.py`, `skin.py`, `gear.py`, `move.py` (people, armour, cloth, springs); `beast.py`, `prowl.py` (four legs; bend `body` and `head` into other animals); `../flesh/sculpt.py` (carve any smooth solid from formulas: use it for serpents, roots and shells); `watcher_gate.py` (large carved stone); `bird.py`, `flock.py` (birds: a carved body with painted feathers, wings of real great feathers that fold, open and bend, and how they beat; `eagle.py` shows it used). Paint the body feathers on. Feathers laid over the body leave dark holes at board distance, and thick wing arms read as a man in a bird suit.

## Before you call it done

- `strip.py` pictures of walk, two attacks, cast and death at every star. Look for feet that slide or sink, cloth through legs, gaps at armpits and hips.
- `OF=<id> node court.mjs out.jpg "line:1;fight:6" .5,.42,5.6,.5 1000,760`: on Agora's own board, standing and fighting. Always give the four camera numbers.
- The black-shape test: the three stars side by side, filled black, can be told apart.
- The limits above, as printed. Say so plainly if one is missed.
- No errors from the page, and with the switch off the game loads what it did before.

## The gate

`node gate.mjs <id>` checks the facts, the files, the weights and the strength, with no browser, in seconds. It has to say `ready`.

- The id is the one in `/mnt/project-files/roster/list.json`: kingsgate, tomblion, gallu, asag, gugalanna, ramthicket and so on.
- `kinds` holds ONE of beast, serpent, winged, guardian, trickster, deathless. `role` is one of Agora's ten. Take both, and the cost, from the list. Anything else stops a match dead when a rival buys the champion.
- Strength is set with `p` in `ab`, and `hpMul` and `atkMul` in `data`. Aim for 45 to 60 per cent.
- `art/<id>.webp` is the cut-out that stands in until the figure loads: `CLEAR=1 python peek.py TAG out.png "-30,8,0,1.2,3.4" 1000`, then trim it and save it under 640 by 900.
- `realm` is its own people, from the list. `finished.js` puts it in the nearest land that is live.

Then the champion is joined and looked at once more, and its one line goes in `finished.js`.

## Traps

- At three stars Agora adds a gold rim where a surface turns from the eye. A leaf or feather card whose back shares the front's normal goes pale: give each face its own.

- Pure metal goes black in the courts: `metal` materials are packed at 42 per cent metallic for that reason.
- Strikes and spells are drawn only in Agora's night courts. `samples.html` uses one.
- See-through material must be cut out (`mask`), never blended.
- The first word of a material decides its finish: `hide` matt, `metal` polished, `silk` keeps its own values.
- `KEEP=1` reuses the painted skin in `/tmp`. Leave it out after changing the body or the skin.
- No Urartu, Dilmun, Elam or Akkad. No name for a figure that history leaves nameless.
- Agora, Anatolia and Yew are read only. The Saga lock stays: test in `mode=quick`. No paid credits. Finished champions go live through the gate (Will, 28 December); builders push to their own branch only.

## Room on the live site

- Will set Concord's limit at 600 MB on 29 December 2026 (it was 300; GitHub itself allows 1 GB). Main is about 150 MB and all 42 new champions bring it to about 400, so they fit.
- Aim for 5.5 MB a champion, everything together (three figures, cards, icon, cut-out, voice). The gate refuses more than 7.5.
- What takes the room: shape is about half, pictures a quarter, movement and joint names the rest. Fewer faces and fewer joints save more than smaller pictures do.
- Every version of a model that is pushed stays in the repository for ever. Push the three figures when they are finished, not after each try.

## The picture test, before you send one in

`gate.mjs` counts; it can't see. The first four of the second batch (Shamir, Dog of Tyre, Eagle, Warrior of Shihan) all passed it and
all came back for how they looked. Take a close picture of each star (`court.mjs`, `far` about 2.6, from the front) and put it beside
the painting. Send the champion in only when every answer is yes.

1. **Face.** Is it the painting's face: the same skull, brow, eye and mouth? No smiles, no dot eyes, no toy. Look from
   straight ahead and from both front corners (`yaw` .5 and -.5, `far` about 2): a jaw or a neck seam hides from the front.
2. **Outline.** Filled in black, does each star stand and lean as its painting does, with the same proportions?
3. **What it's made of.** Is the surface the painting's own (wet flesh lit from inside, polished basalt, fur in clumps), or flat paint
   with a pattern on it? Is anything smeared or blurred close up?
4. **Cloth and stone.** Does cloth hang and fold against the body? Does stone break in sharp planes?
5. **Placing.** Is it on its base, and is three stars plainly the grandest of the three?

Agora stands a figure by the middle of its whole box, so a lopsided one (a wing out, a tail behind) stands off its square: `footing()` at
the end of `bird.py` puts that right.
