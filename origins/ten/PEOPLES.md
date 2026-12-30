# The ten peoples in the live matches

`lands.js` holds one table, SHOP: which peoples a match opens and how many champions of each its shop has. A match that is not in the table keeps Agora's three broad homelands, so taking its line out is how to go back.

- **Saved matches.** A new match notes its peoples under `concord.<session>.origins.v2`. A match picked up again uses that note, so a later change to the table never touches it. A match begun without a note keeps the old rules, and one begun with Ur's first Sumer and Babylon split keeps `iraq.js`.
- **The shop** is the table, not a wide draw. The champion who travels with you is added on top.
- **Steps** are 2, 4 and 6. Hittites stop at 4 (TOP in `lands.js`) because only four are built; take that out when the Double-headed Eagle and Ullikummi arrive.
- **Rivals** take one people each (`link/agora.js`).
- **Gold** from Phoenicia and the King's Highway: `match.js`. Rivals get theirs too.
- **What favoured Mesopotamia** (Ishtar, Marduk, the Tablet, Hammurabi) favours Sumer and Babylon (`battle.js`, `layers.js`). Babylonians alone lay free bricks at the Ishtar Gate.
- **Dragons** come with their people. Zahhak hatches for the Deathless and comes to every match.
- **Not in it:** the sea trade trial and Agora's quick match.

## Tests

    for m in marib; do MODE=$m node --import ./tests/origins/hook.mjs tests/origins/proof.mjs; done
    tests/origins/all.sh marib 48 8            whole matches; OLD=1 in front plays them as they were, SIMPLE=1 with a weak player
    MODE=all node --import ./tests/origins/hook.mjs tests/origins/bonus.mjs 400
    node tests/origins/page.mjs marib          the real page; add a folder and 3d for the traits list in the court
