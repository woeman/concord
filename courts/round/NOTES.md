# The round arenas

Will, 2 January 2027, for Jordan, Syria and Israel: "we want expanded arena scenes … able to pivot and pan around the camera so that we can see different angles of the arena itself. I want it to be a fully immersive arena. That the player is playing in."

Three whole places with Agora's board in the middle, built on every side so the camera can go anywhere in them:

| Match | Folder | Place |
|---|---|---|
| Dhiban | `jordan/` | A terrace above the Arnon gorge: the palace, the black stone, the Dead Sea beyond |
| Palmyra | `palmyra/` | The great crossing at first light: the colonnade, the Temple of Bel, the spring and the palms |
| Megiddo | `israel/` | The palace court in spring: the gate, the stables, almond blossom, the valley |

No holy figures, no readable inscriptions, no mosques, churches or ruins in Syria, no temple in Israel.

## How it works

1. `build/<place>.py` makes the place in Blender and bakes its light into a few sheets of paint and one `world.bin`. `build/GUIDE.md` has the rules, `build/place.py` the work.
2. `engine.mjs` draws it. Nothing is lit while you play, so it costs little: paint, grain, haze, sky, water, copied plants and people, cloth, fire, smoke and birds.
3. `camera.mjs` is the camera. WASD moves, IJKL turns, Z and X zoom, arrows step through the named views, Escape or the house goes home. Dragging and the wheel work too. It never goes through a wall, the ground or the edge. Agora's own camera is left alone: ours lends the picture a pose each frame.
4. `board.mjs` stands in for Agora's board. `play/door.js` says which matches get one (`ROUND`). Board, squares and rules are Agora's.
5. `stand.low` in `courts/framing.js` lowers the opening view on wide screens so the place shows above the board. Only these matches set it.

If an arena can't be fetched in 45 seconds, the match is held in the Sapphire court as before. A machine with four cores or less takes the `-lite` sheets.

## Look and check

- `courts/round/look.html?place=jordan` shows a place without the game. `&round=jordan` on any Agora match tries it there.
- `tests/round/arena.mjs <mode> <folder>` pictures and counts, `tests/round/play.mjs <mode> <folder>` real keys, `tests/round/camera.mjs` the camera, `tests/round/others.mjs` the matches that must not change.
- `HIGH=1 tests/speed/court.mjs <mode>` counts the load at full quality: Dhiban 176 draws, 772,000 faces, 520 MB of pictures; Megiddo 218 draws, 859,000 faces, 432 MB of pictures; Palmyra 208, 797,000, 462 MB; Yemen's match in the Sapphire court 242, 1,026,000, 326 MB. Not timed on Will's Mac.

To take one away, remove its line from `ROUND` in `play/door.js`: the match goes back to the Sapphire court.
