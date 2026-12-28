# A bigger floor for Agora: the trial, 28 December 2026

Will asked "expand the board?". This is the answer and how it was reached. Nothing here is on for players: the only way in is `&board=` in the address of `play/`.

**Our view: leave the board at 7 by 8.** The floor is not what limits a fight. A side has seven or eight creatures late in a match and already leaves about three squares in four bare. More squares only add bare stone.

## What was measured

12,000 simulated matches: ten boards, the six Middle East matches, 200 of each. The player is Agora's own "sensible player" (`tools/playtest-saga.mjs`), so today's board gives exactly the numbers that tool gives. "Late" is round 14 on. A side is counted as the average of the two teams.

| Board | Late fight | Floor filled, late | Time with nobody in reach | Rounds in a match | Player wins |
|---|---|---|---|---|---|
| 7×8, today | 20.6 s | 27% | 19% | 18.5 | 31% |
| 8×8 | 20.3 s | 23% | 19% | 18.4 | 28% |
| 9×8 | 20.5 s | 21% | 19% | 18.5 | 30% |
| 7×10 | 20.3 s | 21% | 26% | 18.5 | 33% |
| 9×10 | 20.5 s | 17% | 27% | 18.6 | 32% |
| 7×8, one more creature a side | 21.2 s | 30% | 17% | 18.0 | 33% |
| 7×8, two more | 22.0 s | 34% | 16% | 17.8 | 36% |
| 9×8, one more | 21.4 s | 23% | 17% | 18.0 | 33% |
| 9×8, two more | 22.4 s | 26% | 16% | 17.7 | 35% |
| 9×10, two more | 22.2 s | 21% | 23% | 17.8 | 35% |

With 1,200 matches a board, a gap in wins of under about 4 points is chance. So size alone changes neither the length of a fight nor who wins. Longer boards make creatures walk more.

Does a bigger board make where you stand matter more? Barely. Real late armies met again and again with one side standing in 24 different ways (`placement.mjs`). Standing alone moves the chance to win by about 21 points on today's board and about 22 on each bigger one. The sample is small (24 to 33 pairs of armies a board), so that is no difference.

What does change a fight is more creatures: fuller, a second or so longer, slightly easier for the player, and the match ends a little under a round sooner. If Will wants fuller fights, that is the thing to try, on today's board. It needs no new art. It does put more figures on screen, which matters while the game is being made lighter for the Mac.

## Does it fit the courts?

- Birkleyn, Hegra, the Sun Court and the Ishtar Gate: yes. One more square on every side is still level paving (`room.mjs` reads the ground from each picture's relief). But the 7 by 8 floor is part of each picture, for wide screens and for phones, so a bigger one means painting all of them again. For the trial, `floor.js` lays the bigger floor out of the picture's own stone.
- The Sundering (match 1): the outer columns run over the carved rim and right up to the philosophers' stands. That court breaks apart at the first knockout, and it is cut to 7 by 8. It would need rebuilding, not repainting.
- The Drowned Shrine picture and the sea in match 6 were not checked.

## What this cannot tell

- The simulated keepers stand in a block in the middle, however wide the floor. A person might spread out. The placement test is the only part that tries that.
- No person has played on a bigger board. Late armies in the pictures are set up by hand to be the same on each.
- Phones were not looked at. A wider floor makes every square smaller there.

## Doing it again

    board/trial/run.sh                                  # all of it, on four cores about 15 minutes; a stopped run is taken up again
    cd board/trial && SIZE=9x8 node --import ./hook.mjs placement.mjs 60
    node board/trial/room.mjs
    node tools/serve.mjs 8123 & then open /concord/play/?game=agora&mode=buried-treasury&s=anything1&board=9x8 (write a plus as %2B, as in 7x8%2B2)

`size.js` is the one list of what changes in Agora's files, each made to the text as it loads. If Agora changes underneath it, it stops and says so. To take the trial out, delete this folder and the two lines in `play/door.js`.
