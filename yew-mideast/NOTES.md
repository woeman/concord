# Notes for the lead

The Ishtar Gate battle is playable from start to finish at `/concord/yew-mideast/`. The design, the sources and what is invented are in `docs/YEW-MIDEAST.md`.

## To join it to the link

It is a page of its own, so no import map is needed. In `play/door.js`, first line of `yew: () => {`:

```js
if (q.get('battle') === 'ishtar') return { url: own('yew-mideast/index.html'), put: [], early: ['link/yew.js'] };
```

Tried with that line put in by a test: the page opened through the door, `CONCORD.ready` was true, and the shell's record showed the wave and then the win.

- `window.Yew.b` is as in Yew: `phase`, `wave`, `companies`, `gold`, `result`. `stakeTotal` is 0, so your rule of 5 crowns instead of stakes applies.
- Here crowns are called **bricks**. A slip that says "crowns" will look wrong.
- `window.Yew.gate.gift('lions' | 'bulls' | 'dragons')` lays that course early, for a brick course finished in Agora. Safe at any time, once each. `?gifts=lions,bulls` does the same at the start.
- `window.Yew.gate.state()` gives everything in one object. Events: `yew:ready`, `yew:wave`, `yew:waveover`, `yew:over`, `yew:leave`. A page that frames it gets the same by `postMessage` as `{yew: 'wave', ...}`.
- **Leave** goes to Concord's front page unless something calls `preventDefault()` on `yew:leave`.
- After a wave the camera shows the gate for five seconds before the council opens.

## Saves

The page puts `concord-` in front of every key that starts with `yew-` or `yew.`. It reads the player's speed and sound the first time and writes only its own. Checked: a Yew save was the same before and after, and Yew still opened.

## Where the files come from

`over/` holds patched copies of six files from woeman/yew, branch `gh-pages`, commit **e8e0bb3**: `play.js` and `render/` `arms`, `battle3d`, `ground`, `horizon`, `scenery`. `index.html` is made from the body of `play.html`. Do not edit them. Change `tools/changes.mjs` and run:

```
node yew-mideast/tools/copies.mjs path/to/yew
```

It stops and names the line if Yew has changed underneath it. All other code, art and sound is read from `/yew/`.

To move this into Yew one day: copy `data/`, `sim/works.js`, `render/`, and turn the lines in `tools/changes.mjs` into edits.

## For STATUS

Yew, Ishtar Gate: first playable version done. Five waves, win and lose. Played by script on desktop and phone sizes, not yet by a person.

## For DECISIONS

- The battle is inside the wall, not outside it, because the gate is unfinished and that is where the hole leads.
- The enemy is clay, so nobody real is the enemy.
- Lions go on the gate as well, to match Agora. The page of sources says that is not how it was.
- Twenty of the 178 are the lost company. The rest are brickmakers.
- The sun is in the north.

## For ART-WANTED

All of these have a working stand-in, drawn by code or taken from the game.

| File | Size | What |
|---|---|---|
| `yew-mideast/art/loading.webp` | 1600 x 1200 | The unfinished gate before sunrise, scaffolding, lamps. Keep the middle quiet for the title |
| `yew-mideast/art/victory.webp` | 1200 x 900 | The gate finished, doors shut, dusk |
| `yew-mideast/art/defeat.webp` | 1200 x 900 | The kiln cold, blue bricks standing round it |
| `yew-mideast/art/mason.glb` | under 15,000 triangles, Yew's skeleton | A brickmaker in a plain linen kilt. They wear Yew's villager clothes now |

Music: Yew's own is used. An oud or lyre version of the battle track would suit.

## Not done

- No person has played it, and the speed has not been measured on a real phone or laptop. The city is one more large mesh than Harfleur has.
- The masons, the lost company and the men-at-arms all wear Yew's existing clothes.
