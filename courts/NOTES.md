# Agora's courts in their real places

Some of Agora's six Middle East matches had rooms that belonged to no particular place. In a Concord window they are held where Concord says they are.

| Match | Place | What you see | File |
|---|---|---|---|
| 2 The Drowned Shrine | Birkleyn, eastern Turkey, where the Tigris comes out of the mountain | Inside the cave, looking out: slate-blue limestone, two streams running past the court to join in the snow, icicles, lamps, a king's picture and his words by the mouth | `birkleyn.js` |
| 3 The Buried Treasury | Hegra, north-west Arabia | A court before red rock tombs in hard sun: stepped tops, eagle and urns over the door, a cistern, god-stones, camels at rest under a goat-hair awning, and the tablet the match is about in the tomb's doorway | `hegra.js` |
| 4 The Sun Court | Susa, south-west Iran, about 1150 BC | The court before the temple of Inshushinak just after sunrise: turquoise glaze and honey brick, a stepped temple with bronze horns, the black stone of the law at the foot of its stair, two glazed bulls, a sacred grove, and the plain with its river below | `susa.js` |

Agora's own floor, camera, rules, tide and champions are untouched. So is `woeman/agora`: on its own page the rooms are as they were.

## How it works

- Agora keeps each Saga room as one picture made in Blender, laid over a low relief of its depth and drawn by its own `film.js`. Ours are made the same way, from the same cameras, so they cost the machine what Agora's own rooms cost.
- `play/door.js` adds a line for each to the page's own import map, so that Agora's request for its room is answered with ours. The list is `courts.js`. Take a line out and that room is Agora's again.
- `place.js` loads our picture. If it can't be reached, it opens Agora's own room instead, so a match never waits on it.
- To look at Hegra without playing up to it: `play/?game=agora&mode=buried-treasury&s=anything`. That is Agora's own public preview of the room. For Susa it is `mode=sun-court`. The Saga stays locked, as in Agora.

## Making them again

`build/hegra.py`, `build/birkleyn.py` and `build/susa.py` are the whole of each place, in code (Susa's carvings are drawn in `build/susa_relief.py`). They use the makers in Agora's `blender/saga-film`, which they read and never change. Needs Python with `bpy`, `numpy`, `scipy`, `opencv-python`, `OpenEXR` and `Pillow`, and Agora beside this repo (or `AGORA=` its path).

    python3 hegra.py desk 1545 48 /tmp/d.exr      # about 25 minutes on four plain cores
    python3 hegra.py phone 2240 48 /tmp/p.exr
    python3 bake.py hegra /tmp/d.exr /tmp/p.exr   # writes saga/film/hegra*

`DRAFT=2` halves the detail for a quick look. The letters over Hegra's door need Noto Sans Nabataean (SIL Open Font License); give its path in `NABATAEAN`. Without it the panel is blank.

## What is true, and what is not

- **Hegra.** The fronts follow the real ones: crow-steps, a hollow cornice, pilasters with plain horned capitals, a gabled door with urns and an eagle, usually headless now. Nabataean mason's work was cut from the top down, so the living rock stands round each front. The first line over the great door is the real opening of these tombs' inscriptions, *dnh kpr' dy 'bd*, "This is the tomb which … made". No name follows, because the tomb is ours. The rest is worn past reading. The Nabataeans often pictured a god as a plain standing stone; there are three beside the stair. The tombs at Hegra stand further apart than this, and the tablet is Agora's story, not history.
- **Birkleyn.** Two Assyrian kings, Tiglath-Pileser I and Shalmaneser III, had their pictures and words cut in the rock here. The real pictures are about a metre high. Ours are larger so that they can be seen, and the wedges on them are marks, not a text. The altar, the paved court and the second stream are ours.
- **Susa.** The Elamites are who you play in match 4, so this is their Susa, about 1150 BC, and not the later Persian palace with its rows of archers. From the temple of Inshushinak, a god of justice, come the bull-men guarding palms and the goddesses in moulded brick (pieces are in the Louvre). The kings of Elam really did carry these stones home from Babylonia: Hammurabi's law, Naram-Sin's victory stele, boundary stones and an old Akkadian obelisk. The wall plaques with a knob, the door set with rods of black and white glass and the glazed bull are from Chogha Zanbil, a day's walk away. An Assyrian king boasted of breaking the bronze horns off the temple. A bronze table with snakes and bronze posts were dug up at Susa. **Ours:** the temple is far smaller than the real one, and the stones and carvings are larger, so that they can be seen; the layout, the pool and where the grove stands are guesses; the wedges are marks, not a text.
- Nothing here was made with a paid tool or a model from outside. The camels come from Agora's own builders.

## Matches 5 and 6: my view

- **5, Babylon: leave it.** Agora's court already is the Ishtar Gate, blue brick, dragons and bulls. It is the most recognisable of the six.
- **6, the meeting of the rivers: leave it for now.** It is a journey, not a place: its five acts are played on the ground of the five matches before it, so it gains Birkleyn, Hegra and Susa without any work, in the order the water runs. The one thing it never shows is Qurna itself. If anything is added, it should be a last act in the reeds where the two rivers meet, and it should wait until somebody has played that far and says the ending needs it.
