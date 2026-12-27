# The loading picture

One picture stands over the whole table from Begin until every chosen game is ready, then lifts from all of them together. The games' own loading screens and menus are never seen.

- **The picture** is a still of the title's storm over the place, with one lamp a game. A lamp lights when its game is ready. It moves only by CSS transform and opacity, so it keeps moving while the games build. The sill below wears the chosen stone.
- **Ready** is decided in `link/ready.js`, inside each game: built, stylesheets and lettering in, every picture in view loaded, nothing more on its way, three frames drawn. It sets `CONCORD.dressed` and rings the shell. `CONCORD.lifted(f)` runs `f` once the player can see the game.
- **One at a time.** Games build one after another, in every window of the browser, by a browser lock called `concord-loading` (`play/door.js`). A game that takes over 30 seconds gives up its turn.
- **Never trapped.** After 9 seconds, if one game is ready, or after 25 in any case, or as soon as a game fails, there is a button to start with what is there. A late or failed game keeps a small cover over its own seat, with Try again. After 70 seconds the picture lifts by itself.
- **Less to wait for.** Vassalia no longer builds its menu's harbour or its default country first (`link/straight.js`), and its board is built once, when its models are in. What a match needs is fetched while its first page is read (`shell/ahead.js`).
- **Windows of their own** open through `play/window.html`, which has the same picture.
- **Scenes over the wait:** `cover.down({ until })` takes a promise, and the picture does not lift before it settles.

Remake: `pictures.mjs` for the stills when the storm changes. `tools/ahead.mjs` for the lists in `shell/ahead.json` when a map or battle gains files; a list that has fallen behind only fetches less.

Test: `tests/link/cover.mjs`. It looks 25 times a second for a game that can be seen before it is dressed.

Timed in a cloud browser with no graphics card, two games, at 4 MB a second: 15 seconds from Begin if the page before was read for 12 seconds, 19 if not, 12 to 13 the second time. Nearly all of that is the games building themselves. Not timed on Will's Mac.
