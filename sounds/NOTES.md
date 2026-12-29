# Sound

**One music.** Vassalia's recordings play for every window, and no other game's music is fetched. `link/score.js` runs in all three games. A browser lock lets one window play. If it is closed or hidden, another picks up the same piece where it was. Off is off everywhere, and the three volume sliders turn one knob (`concord.music` in the browser). The games' own players are kept quiet by `link/score-vassalia.js`, `score-agora.mjs` and `score-yew.mjs`. The pieces for each map are listed in `score.js`, and a new map needs a line there. To go back, take those three out of `play/door.js`, with `link/score.js`.

**Agora's fights.** Real recordings. `voices.js` stands in for Agora's `creature-voices.js`. A blow is how the champion strikes, on what the victim is made of, with more under it for a great or a critical one. A spell gathers and bursts in its element, and the champion roars. The fallen fall, and cry out. Agora's own fight sounds are drawn by computer, and so are the pure notes it plays for a heavy blow, a critical one and a parry. Both are heard only until the recordings are loaded, or if they cannot be. `FEEL` says what each champion sounds like. **A new champion** can say it in its own file, inside `sounds`: `feel: ['claw', 'rock', 'fire_', 'lion']` (how it strikes, what it is made of, its element, the beast it roars like). Without that, or a line in `FEEL`, it strikes like a club. The words are the names in `index.js`.

**Vassalia's battles.** `field.js` plays them for battle, conquest, loss, revolt and the last round.

**Yew** already mixes hooves, steel, shouts and arrow storms by how fierce the fight is. Nothing was changed there but the music.

**Drawn sounds were tried first and turned down**: Will said they were cheesy, like an arcade game. Do not go back to them. `build/blows.py` cuts and layers recordings into `blows.mp3`, `field.mp3` and `index.js`, and SOURCES.md says where each is from. A blow needs a clear first instant and a quick fall after it: pressed flat, it is only a hiss. `build/hear.mjs` plays one fight with Agora's sounds and with these, for listening and measuring.

**The second set** (29 Dec), after Will heard the first recordings: magic, bites, blunt hits and cuts rebuilt to his words. Fire and water rush in for .62 s (`LAND`) before they strike. Bites are two slowed crunches. Blunt hits are a heavy leather bag. Cuts are knives. Everything is lower, with a growl under it (`grit`). Most of the medieval sword clashes, and every haft, chopping board and small stone, knock like a wooden block when cut short, so only clashes that ring are used: try a new recording alone before layering it.

Tests: `tests/link/score.mjs` (the music), `tests/sounds.mjs` (a fight in the court; `FIELD=1` for Vassalia).
