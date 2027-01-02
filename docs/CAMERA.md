# The camera

Will, 27 December 2026: "this camera zoom in and movement is weird, can we make it better honestly? i want WASD to move the camera, and IJKL to pan the angle. z to zoom in, x to zoom out. arrows to swap between default suggested camera angles."

| Keys | Do |
|---|---|
| W A S D | move over the land |
| I J K L | look up, left, down, right |
| Z, X | zoom in, zoom out |
| Arrows | the next or last good view. Its name shows for a moment |
| Wheel or pinch | zoom to the pointer |
| Drag | move. Right button or Shift: turn. In Vassalia the land stays under the hand |

They work only in the window in use, never while you type, and never with Command, Ctrl or Alt.

## What was wrong in Vassalia

- The wheel moved the board by a fixed jump for every message. A trackpad sends dozens a second, so a light touch flew right in, with no glide.
- It zoomed to the middle of the screen, not to the pointer.
- At the edge of the land the point it looks at stopped and the camera did not, so the whole board tipped.
- A held key waited, then moved in steps.

## How it works

`link/camera.js` runs in each linked window and changes no game file.

- **Vassalia:** the game's own mouse control is switched off, and its last step is kept because the labels and the small map listen to it. Keys, wheel and drags set where the camera should be, and it glides there on a spring that never overshoots. The path is the same at 20 pictures a second and at 60.
- **The round arenas** (Dhiban, Palmyra, Megiddo): a free camera of their own, `courts/round/camera.mjs`. The same keys, the same buttons, all the way round.
- **Yew:** its camera already glides to `field.view`, so only the keys and the wheel changed. It used to go back to following the fight after four seconds. Now a view you choose stays until the next wave, or until the arrows reach "Follow the fight". Q and E still turn it. In an archer's eyes the game's own keys apply.
- **Agora:** its camera is inside a module, so the keys are turned into a steady mouse drag on the picture. The arrows step through Agora's own views. With a creature picked up, they walk it over the board as before.

| Key | What it already did in Agora's shop | Now |
|---|---|---|
| A, S, D, Z | armoury, compare ranks, new shop for gold, undo | the same. Hold Shift for the camera. In a fight, or once you are looking round, they are the camera's |

For just over a second after a fight those four do nothing, so a finger still on D can't buy a new shop.

## The views

`link/views.js` has three or four for each of the six maps, beside the whole land, your own land and from above. Each names the places to keep in the picture, a side and a tilt. The distance is worked out for the window, so half a screen gets its own framing. If a map's place names change, change them there too. Babylon's board has an edge, so there the camera stops before it shows.

## Tests

`node tests/camera.mjs vassalia`, `agora` or `yew` (`BATTLE=ishtar` for one battle), with `tools/serve.mjs` running. Real keys, wheel turns and drags are sent and the camera is read back.

Not tested: a real trackpad, Safari, fingers on a touch screen, and how it feels at full speed on a Mac.
