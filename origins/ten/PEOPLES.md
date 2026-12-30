# The ten peoples in the live matches

`lands.js` holds one table, SHOP: which peoples a match opens and how many champions of each its shop has. A match that is not in the table keeps Agora's three broad homelands, so taking its line out is how to go back.

- **Saved matches.** A new match notes its peoples under `concord.<session>.origins.v2`. A match picked up again uses that note, so a later change to the table never touches it. A match begun without a note keeps the old rules, and one begun with Ur's first Sumer and Babylon split keeps `iraq.js`.
- **The shop** is the table, not a wide draw. The champion who travels with you is added on top.
- **Steps** are 2, 4 and 6. Hittites stop at 4 (TOP in `lands.js`) because only four are built; take that out when the Double-headed Eagle and Ullikummi arrive.
- **How hard**: PEOPLES in `origins/fair.mjs`, the item parts rivals find in each match. The strong script should win about 31 to 38% of matches 2 to 6, 66 to 71% at Ur, 57% at Marib. Measure again after any change to the table.
- **Rivals** take one people each (`link/agora.js`); the shared rivals at Ur keep the people in `link/cast.js`. You begin at Ur with 4 more gold (FIRST_GOLD in `match.js`).
- **Gold** from Phoenicia and the King's Highway: `match.js`. Rivals get theirs too.
- **What favoured Mesopotamia** (Ishtar, Marduk, the Tablet, Hammurabi) favours Sumer and Babylon, whichever are there. Birkleyn has neither, so its two gods favour Phoenicia (Ishtar was Astarte there) and Palmyra (Marduk was Bel): `kin` in `lands.js`. Babylonians alone lay free bricks at the Ishtar Gate.
- **Dragons** come with their people. Zahhak hatches for the Deathless and comes to every match.
- **Not in it:** the sea trade trial and Agora's quick match.

## Tests

    for m in saga saga2 saga3 saga4 saga5 saga6 marib; do MODE=$m node --import ./tests/origins/hook.mjs tests/origins/proof.mjs; done
    tests/origins/all.sh marib 48 8            whole matches; OLD=1 in front plays them as they were, SIMPLE=1 with a weak player
    MODE=all node --import ./tests/origins/hook.mjs tests/origins/bonus.mjs 400
    node tests/origins/page.mjs marib          the real page; add a folder and 3d for the traits list in the court

Matches 2 to 6 need an unlocked browser profile in CONCORD_STATE for `page.mjs`. `tests/link/rivals.mjs` and `tests/link/guests.mjs` cover Ur beside Vassalia.
