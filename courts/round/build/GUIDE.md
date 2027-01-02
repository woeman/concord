# Building a round arena

An arena is one Python file here, `courts/round/build/<name>.py`. It models a whole place in Blender (bpy, already installed), works out the light once, paints it into pictures, and writes `courts/round/<name>/`. The game (`engine.mjs`) draws that, adds fine grain, haze, sky, clouds, water, wind, fire, and moves the camera all the way round. `sample.py` shows every call working in 18 lines. `place.py`, `mats.py`, `plants.py`, `folk.py` and maps/iran/build/models/kit.py are the kit: read them before you begin.

## The quality asked for
A fully immersive place at the level of the best auto-battler arenas, seen from any side and up close: dignified and mythic, never cartoony, never empty, never a model on a plate. From every angle round the board a person should see a composed picture: something near (a wall with depth, a colonnade, a tree, a brazier), something in the middle (court buildings, terraces, people at work), and something far (valley, sea, mountains, city). Give it one clear hero landmark, secondary ones on the other sides, and small true things that reward a close look. Silhouettes must vary. Nothing may float, clip, repeat visibly or end in mid-air.

## Axes and size
x right, y AWAY from the player, z up. 1 unit = one board square = about 1.7 m. A person is 1.05 tall, a door 1.35 wide-open height 1.5, a house wall 2 to 3.5, a great column 6 to 10. The game's axes are x, z (up = y), -y.

## The rules of the plan
- **The board** is x within 3.5, y within 4.25, and the game draws its squares and pieces on z = 0. Philosophers' desks stand at x = ±4.65. Keep |x| < 7, |y| < 7.5 quite flat at z = 0, clear, in full sun (check no shadow falls on it: a wall h high needs to stand h * (horizontal sun / vertical sun) away), calm in pattern and mid in tone so that champions stand out. Put this floor in `s.on('floor')`.
- **The camera** looks from the player's side, 15 units back and steeply down, for play; then it goes anywhere: turns all round, drops to just above the ground, and moves back to 48. It goes round solid things by a map of heights. So from radius 8 to about 13 keep to low things (steps, kerbs, braziers, benches, jars, low walls under 1.2, people), and let tall things start at about 13, with gaps. A complete ring of high wall is a pit: open at least one or two sides to the view. The player's own side (toward -y) must be low out to about 20 so the play view is never blocked, and still be finished, because people will turn round to look at it.
- Ground: `s.land` is rings out to 420. Use r0 a little inside the edge of the paved floor and keep it 0.02 to .06 BELOW the paving there. Sink every wall, step and trunk .3 to 1 below the ground. Nothing with a face lying exactly in another.
- Far things (past 45) go in `s.on('mid', solid=False)`; small buildings of a distant town can be boxes with real roofs, doors and shade.
- Use `tint=` with s.on to vary colour between blocks of the same surface.
- Cut edges: `bev=` on boxes; real reveals in doorways; cornices, plinths, string courses. Depth and shadow are what make it read.

## Light
Use the place's sun given in your brief. Sunlight strength 2.6 to 3.4 with sky light .7 to 1 gives a full range. The painted light and the live light come from the same numbers, so never fake it. Choose the sun so that the hero side is lit across its face, not flat on.

## Limits (the game must not slow)
Standing triangles under 350,000; drawn plants and people under 450,000; kinds of plants and things under 40; `world.bin` under 7 MB. Spend pieces near the board. Plants: an olive is about 1,000 triangles, a tuft 40. Put tufts, flowers and shrubs in drifts along wall feet, paths and edges, never evenly scattered.
Pictures: floor 2048, near 4096, mid 2048, land 2048. Everything in `near` shares one picture, so keep big dull things (long outer walls, far roofs) in `mid`.

## Working
```
THREADS=1 python3 <name>.py shots ["View name"]        # Blender's own picture, PX=800 SPP=8; for modelling
THREADS=2 python3 <name>.py bake draft [floor near mid land]    # paint and write; then look at it as the game draws it:
node look.mjs <name> /tmp/round/<name>/look [view numbers | yaw,pitch,distance,x,y,z ...]    # game axes for the point looked at
```
look.mjs pictures are the truth: they are what the player sees. A draft is blurry in the painted part; judge form, light, colour and composition. `bake half` is sharper and slower. The final `bake full` is done by whoever asked you. The machine has 4 cores shared by three builders: never more than THREADS=2, one job at a time, never wait on a run over ten minutes.
Look at every picture with the Read tool, name what is weakest, fix that, and go round again. At least: the board view, 8 directions round at pitch .12 and .35, three close-ups, the play view backwards. Stop a browser or Blender you started if it hangs; do not touch other builders' processes.

## Scenic views
Give 6 to 8 with `s.view(name, look, yaw, pitch, dist)`: yaw 0 stands on the player's side, pi/2 on the right. Each must be a finished composition with the board in the picture or close by, and the camera must not be inside anything (`inside:false` in look.mjs).

## Never
Holy figures of any faith, readable or made-up inscriptions, modern things, ruins where the place was whole, anything cartoony. Nothing copied from the web.

## Traps already met
- A hanging cloth must be at least .12 in front of its wall, or the wall behind bakes black.
- Two skins closer than .01 flicker at a distance.
- `s.fire` needs a bowl under it; flames are drawn from z upwards, size .5 to .9.
- `s.land`'s height runs through the paving if it has noise near r0: fade noise to nothing inside radius 9.
- Live things take the sun as one value per copy, so very large ones look flat: model those standing (baked) instead.
