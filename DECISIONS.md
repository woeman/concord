# Decisions

Choices made without asking, newest last. Any of them can be changed.

1. **Six matches, one full tower battle.** Yew gets one full battle for the region, at the Ishtar Gate. The other five may get short waves later.
2. **The three game repos stay untouched.** New maps and the Yew battle are separate files here and can be moved across later.
3. **One owner per folder.** The table is in README.md.
4. **No copies of the games, except six files of Yew.** Concord opens each real game and adds its scripts as it loads. The Ishtar Gate needed changes inside Yew's drawing code, so `yew-mideast/over/` holds six changed files. Where they came from is in `yew-mideast/NOTES.md`.
5. **Each session has its own saves.** A linked Vassalia game never replaces one you left on Vassalia's own page.
6. **Agora's own record of matches won is written for real.** A win here counts there. Agora's locks run as they always do. Concord only asks what is open.
7. **The Sundering is the first match for everyone,** because Agora already leaves it open. The other places say they open from inside Agora.
8. **You are the Sumerians of Ur in the first match, with no head start.** Iraq's usual head start was tuned for the Babylonians.
9. **Winning at court is worth 3, 2 or 1 points in Vassalia, not a win outright.** It is a culture victory in spirit. In bot games, more than that decided too many matches.
10. **Hints get vaguer, never wrong.** Two lost fights in a row lower the lamp. It never stays low for more than two turns, and never hides a threat to your capital or the crown. A bright lamp gives reasons.
11. **No hints in Agora.** It has its own coach, and a second voice would crowd a small window.
12. **The question is asked by the Under-Scribe, about a thinker's idea,** never in a real thinker's voice. That is Agora's own rule.
13. **The water comes up from the Gulf:** Basra, then Dhi Qar and Maysan, then Wasit. Land under water pays nobody for a round, then pays silt to whoever holds it.
14. **Yew waits if you look away in the middle of a wave.** The other two wait for you anyway.
15. **For a MacBook Air my pick is side by side.** Both games stay readable at 1280 by 800. One large is better for three games. Separate windows are best on a big monitor.
16. **A phone shows one game at a time.** It is not a good way to play yet.
17. **A linked session can be left and picked up later, in both games.** Agora's match saving was switched off on 18 December. Concord asks for it (`saves=1`) in linked windows only, and keeps the match in Concord's own place. Agora on its own page is as it was. To undo it, take out one line in `play/door.js`.
18. **Makkah and Madinah are on the Arabia map but outside the game.** Nobody can hold, attack or cross them, and they earn nothing. They show as their names on pale ground, with no pieces and no building.
19. **Saudi Arabia is the second new map,** after Iran. Yemen and Ethiopia are not started. The Red Sea crossing is written in STORY.md but not built.
20. **Concord uses the games' live addresses:** `/Anatolia/play/`, `/Agora/` and `/yew/`. The local server uses the same ones.
21. **Vassalia's score waits under a seal if Agora is still going.** Before this, Vassalia named a winner and the court's points could change it afterwards. The seal opens when Agora ends. You can break it early, and the court then counts as it stands.
22. **Smaller gifts from the court to the land.** The first build made a strong player win 79 sessions in 100, where the game alone gives about 55. Two numbers came down: the lamp's extra good now stops once you lead by 3, not 5, and the court's points at the end are 2 for first and 1 for second or third, not 3, 2 and 1. I also tried halving the food the silt pays, but then a poor Agora match cost you the land, so it stays at 2. To change them back: `lamp` and `laurels` in `link/links.js`, and the seal in `link/vassalia.js`.
23. **A finished game stays finished.** If you leave after one game has ended and before the other, coming back shows how it ended instead of starting it again.
24. **No "Play again" inside a linked window.** Vassalia's and Agora's own restart buttons would have led out of the session, so they are hidden there. Concord's "Back to the map" does that job. The games' own pages still have them.
25. **On half a laptop screen Vassalia's bar leaves out the map's name,** because it was pushing your points off the edge.
26. **The games meet when Agora's tide rises, and drift freely between.** Three meetings at most. Whoever is first waits, with a button to go on alone. A strict lock on every turn would have left one window idle most of the time.
27. **The first philosopher you invite sits in both games,** in a fourth chair in Vassalia, and the card in Agora says what they would do there. Only the first, so the choice matters. If a rival had them as chancellor, they leave that rival for you.
28. **What the philosophers do in Vassalia is new and small.** In a quick game Vassalia's own gifts for Al-Ghazali and Ibn Sina do nothing helpful, because unrest and research are switched off.
29. **The crown's free look lasts after Vassalia ends,** if you held the crown at the end.
30. **Match 2 has a map of its own, the headwaters of the Tigris,** instead of all 81 provinces of Turkey. Beside Agora those are too small to press, and a game of them runs near an hour. This one has 22 provinces and 8 rounds, and the match's own cave stands next to your capital. Vassalia's Turkey is untouched. To go back, change `tig` to `tur` for match 2 in `shell/places.js`.
31. **You are the Nabataeans at Hegra and the Elamites at Susa.** Both built or took the thing the match is about: the tombs, and the stone of the law. Each wins about half its quick games.
32. **At Susa the water comes to Bushehr first and Khuzestan second.** The other way round, your capital went under in the first flood.
33. **Every place has its own ending** and its own note on what is true there, in `shell/endings.js`.
34. **Models are looked at close up before they go in,** with `tests/close.mjs`: front, side and above. New ones are built in code or are free to use, with the source written down.
35. **One look for all three games in a session.** The place you are playing in dresses every window, in its own colours. Will said yes to it on 27 December. The battlement button in the strip turns it off. See `docs/LOOK.md`.
36. **Nothing hangs over an edge.** `maps/footing.js` sets any house, tree or hill that reached out over the gap between two lands back on its own land, on every map. `tests/footing.mjs` checks a board. A few of Iran's and Iraq's tallest mountains still lean out slightly, because their land is too narrow for them.
37. **Speed is never bought with beauty.** The game you are in draws first and the others wait, and far things are drawn plainly only where the eye can't tell. See `docs/SPEED.md`.
38. **The first encounter is open to everyone.** Will said yes on 27 December. Match 1 is now Agora's own first encounter, with its rising tide and 60 health, for a player who has never opened the Saga. `link/first.js` lends that one match while it is open and stores nothing, so matches 2 to 6, Agora's own pages and its lock are unchanged. Watch mode still shows the ordinary Sundering. `tests/link/first.mjs` checks all of it.
39. **The flood is seen, not told.** One wave crosses every window when the tide lands, and a waterline in the strip shows how near the next one is. No words on either.
40. **One ending at a time.** If the court ends while the land waits, the land's turn waits for you to come back, for at most 25 seconds.
41. **A gift says why it came.** "You beat Hana", not "A lamp is lit". The sizes are the same. `docs/PLAYTEST.md` has what was seen in whole matches, with pictures.
42. **One carved look, in five stones.** Will found the first look too cartoony beside Agora, then picked the second, quieter try as the default and asked for the other four as themes. Every place now wears it in its own colours, with its own sign and beasts. Before a match you choose slate, basalt, limestone, clay or a manuscript, and the button in the strip changes it later in every window at once. In the two light ones, Agora's menus stay on dark stone, because their letters come in many pale colours. See `docs/LOOK.md`.
43. **One word each.** Vassalia is Take, Agora is Outlast, Yew is Hold. Al-Farabi is Faster, Al-Ghazali is Elusive and Ibn Sina is Shielded. Will said yes on 28 December, and picked Elusive over Untouched because he makes only 6% of blows miss, 12% at best. All of them are in `link/words.js`.
44. **One set of camera keys in every window.** Will asked on 27 December: W, A, S and D move, I, J, K and L turn and tilt, Z and X zoom, and the arrows step through good views. Two things give way. In Agora's shop A, S, D and Z already open the armoury, compare ranks, deal a new shop for gold and undo, so there they need Shift; in a fight they are the camera's. In Yew the arrows used to move, and now change the view. A view you choose in Yew stays until the next wave. See `docs/CAMERA.md`.
45. **One loading picture.** Will disliked games loading separately in their old look. The storm over the place now covers the whole table until every game is built and dressed, then lifts from all at once. Games build one after another rather than together, and nobody is kept waiting by a slow or failed one. `shell/cover/NOTES.md`.
46. **Matches 2 and 3 have courts of their own.** In a Concord window Agora's Drowned Shrine is held in the cave at Birkleyn and its Buried Treasury before the tombs of Hegra. Floor, camera, rules and tide are Agora's, and so is the room that opens if ours can't be reached. Will saw the pictures and said yes on 28 December. To go back, empty the list in `courts/courts.js`. See `courts/NOTES.md`.
47. **Match 4 is held at Susa,** before the Elamites' own temple, not among the later Persian archers, because the Elamites are who you play there. The stone of the law stands at its stair. See `courts/NOTES.md`.
