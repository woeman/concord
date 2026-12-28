# Sound

**One music.** Vassalia's recordings play for every window, and no other game's music is fetched. `link/score.js` runs in all three games. A browser lock lets one window play. If it is closed or hidden, another picks up the same piece where it was. Off is off everywhere, and the three volume sliders turn one knob (`concord.music` in the browser). The games' own players are kept quiet by `link/score-vassalia.js`, `score-agora.mjs` and `score-yew.mjs`. The pieces for each map are listed in `score.js`, and a new map needs a line there. To go back, take those three out of `play/door.js`, with `link/score.js`.

**Agora's fights.** `voices.js` stands in for Agora's `creature-voices.js` and passes everything on to it, so each champion keeps its own voice. On top it plays what the blow is made of, what it lands on, extra weight for great and critical blows, a burst in the spell's own element, and the fall. `FEEL` says which for each champion. **A new champion** can say it in its own file, inside `sounds`: `feel: ['claw', 'rock', 'fire_']` (how it strikes, what it is made of, its element). Without that, or a line in `FEEL`, it strikes like a club. The words are the names in `index.js`.

**Vassalia's battles.** `field.js` adds them to battle, conquest, loss, revolt and the last round.

**Yew** already mixes hooves, steel, shouts and arrow storms by how fierce the fight is. Nothing was changed there but the music.

No recordings are used. `build/blows.py` draws `blows.mp3`, `field.mp3` and `index.js` from numbers. `build/hear.mjs` draws one fight with and without all this, for listening and measuring.

Tests: `tests/link/score.mjs` (the music), `tests/sounds.mjs` (a fight in the court; `FIELD=1` for Vassalia).
