# Status

Sunday 27 December 2026. Playable, not yet polished. No person has played it through by hand.

## Playing it

On a computer with Node: put `woeman/Anatolia`, `woeman/agora` and `woeman/yew` (its `gh-pages` branch) in folders beside this one, run `node tools/serve.mjs`, then open http://127.0.0.1:8100/concord/. Once GitHub Pages is on for this repo, it is https://woeman.github.io/concord/ and needs none of that.

## What is done

| Stage | State | How it was tested |
|---|---|---|
| 1. The link | Done. 20 links in both directions | Run in Chromium against copies of the games built with their own site builders. Those pages match the live sites byte for byte |
| 2. Design and story | Written: DESIGN.md, STORY.md, `story/` | Numbers from 600 to 700 bot games a row |
| 3. The shell | Title, three layouts, question, ending, leaving and coming back | Looked at 1440 x 900 and 1280 x 800. Title also at 390 x 844 and 2560 x 1300 |
| 4. Vassalia (Iraq) with Agora (The Sundering) | Playable from start to ending | 32 fast sessions, won and lost in each game, no page errors. One session played itself at watching speed from title to ending |
| 5. Iran | Playable, and linked | 4,000 bot games: houses win 20 to 29 percent, where 25 is even. 4 fast linked sessions |
| 6. Yew | A first Ishtar Gate battle of five waves, linked. Agincourt links as well | Whole battles to a defeat and to a victory, no page errors |
| 7. All three games | Works | Played through once, fast |
| 7. Saudi Arabia | Playable, and linked | 4,000 bot games: 21 to 31 percent. 9 fast linked sessions |
| 7. Watch mode, `?watch=1` | Works | Title to ending in 6 minutes, flat view |
| 7. The Red Sea crossing | Written, not built | |

A fast session is the real games and the real links, with scripts choosing the moves and the fights worked out at once.

## Times

| What | Time | How it is known |
|---|---|---|
| Vassalia, Iraq, 7 rounds | 95 seconds | Measured with nobody at the controls |
| Agora, The Sundering | about 9 rounds, over 2 minutes of fighting | 24 matches by Agora's own simple bot, which nearly always loses |
| The same match with its Saga rules | about 15 rounds, or 19 for a bot that usually wins, and 5 to 6 minutes of fighting | The same, and the design thread's own runs |
| The other five Agora matches | 12 to 18 rounds, 3.5 to 6 minutes of fighting | The same, 20 or more matches each, without what a carried champion or a stage adds |
| Yew, Ishtar Gate | about 4.5 minutes of battle at its usual speed | Measured, without the planning between waves |
| A person's session | not known. The design aims for 45 minutes | Nobody has played one |

One map for each match looks right: an Iraq game is 7 rounds and a Sundering match runs from about 9 rounds to 19. It needs a real person to confirm it.

## What does not work, or has not been tried

- **Matches 2 to 6 have not been played through the link.** Agora opens them, and its lock was left alone. Their maps were linked with The Sundering instead.
- **Winning is uneven.** In fast sessions the outcome swung a lot with how the scripts played. A player who builds and never takes a hint often loses.
- Not tried: Safari, Firefox, a real phone, sound by ear, and speed on a real graphics card. The test machine has none.
- If you reload one game's window by hand, it loses the link. The table notices and offers to bring it back.
- A phone shows one game at a time and is not a good way to play.
- Three games side by side are tight on a laptop. One large and two small is better.
- Yew does not come back half way through a battle. Vassalia and Agora do.
- Vassalia on its own page has a bug at about 700 pixels wide: the turn panel fills the screen. Concord works round it. The fix is in `patches/`.
- Offline play is a plan only, in docs/OFFLINE.md.
- Many pictures are stand-ins. See ART-WANTED.md.
- Someone who knows each faith should look at the Arabia map and the Red Sea scene before they are widely shared.

## Next

1. A person plays one whole session, and the timing and link sizes are set from that.
2. Matches 2 to 6 through the link, once Agora is unlocked in that browser.
3. The Red Sea crossing.
4. Short Yew waves for the other matches.
