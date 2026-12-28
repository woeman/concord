# How the link works

Written after running it, on 27 December 2026, against Vassalia `3f924cf`, Agora `5f04d49` and Yew `e8e0bb3` (branch `gh-pages`).

All three games and Concord live on one web address, so the browser lets their pages share storage and talk to each other. Concord opens each game through a **door** (`play/`). The door fetches the game's own page, adds a few scripts to it, changes the address to the game's real one, and shows it. **No file of any game is changed or copied.** From then on it is the real game, with a small post office inside it.

## The pieces

| File | What it does |
|---|---|
| `play/door.js` | Opens a game. If a game has changed so the scripts no longer fit, it says so instead of half working |
| `link/early.js` | Runs first. Sends the game's saves to Concord's own copy, lowers the sound when you look away, passes on Concord's keys |
| `link/bus.js` | The post. Each game writes letters (`concord.<session>.ev.<game>`) and how it stands (`concord.<session>.st.<game>`) |
| `link/links.js` | The table of links: what starts each one, what it gives, its limits. **Change sizes here** |
| `link/guests.js` | The philosophers who sit in both games, and what each does in Vassalia |
| `link/words.js` | One verb for each game and one word for each philosopher. **Change those words here** |
| `link/sages.js`, `sages.css` | The philosophers' cards in Agora, said in one word and acted out |
| `link/meet.js` | The meeting points: which turn goes with which tide, whether the other window is open, and the strip that says who is waited for |
| `link/asks.js` | The question for each place, and what each answer does |
| `link/clear.js`, `clear.css` | **Where notices may stand.** Never on anything you press or read. See below |
| `link/slip.js` | The strip of paper that says what has arrived |
| `link/vassalia.js`, `agora.js`, `yew.js` | What each game tells the others, and how gifts land in it |
| `traits/list.mjs`, `list.css` | Agora's team traits, always in sight, with a card beside each; and its seldom-used buttons under one. Taking `traits/list.mjs` out of `play/door.js` puts Agora's own back |
| `lab/` | A bare page showing every letter as it is sent. It can send test ones |

Letters wait. If a window is shut or asleep its post is there when it comes back, and each letter is read once.

## What can be read and changed

| | Read | Changed | How |
|---|---|---|---|
| **Vassalia** | Everything | Goods, armies, score, hints, who you play, floods | Its functions are ordinary page scripts, so a script added after them can wrap them by name |
| **Agora** | The whole match | Gold, experience, health, items, creatures, free looks | The match lives inside a module. It is caught as it is made, by waiting for the first object given a property called `foes`. Undo is followed too |
| **Yew** | The whole battle | Crowns, stakes, heart | Yew already hands it out as `window.Yew.b` |

**Knowing if a window is open.** Each game holds a browser lock (`navigator.locks`) named for itself while its page lives, and the browser drops it however the page ends. A timer would not do, because browsers slow the timers of a covered window. Without locks, a game that has said nothing for two minutes counts as shut.

Gifts land at the start of your turn (Vassalia), before the shop is dealt (Agora), or between waves (Yew). Never in the middle of a move.

## The shared flood

`link/flood.js` draws one wave across every window when the tide lands. Vassalia starts it when its land goes under. If Vassalia is not playing, or has finished, Agora starts it. Each window works out where it stands on the whole screen, so the wave runs on from one to the next, in windows of their own too. It is a picture only: it takes no clicks, changes nothing, and does not start in a window where a Yew wave is being fought. With reduced motion set, it fades in and out instead.

`shell/tideline.js` is the thin river at the foot of the strip. `shell/telling.js` writes the last page's account from the letters. When the court ends while the land is waiting, the land's turn waits for you too, for at most 25 seconds.

## The shared rivals of match 1

`link/cast.js` lists seven powers with a ruler, a homeland and a class for Agora. The names, capitals, colours and arms are Vassalia's. When match 1 starts with Vassalia and Agora in it, `shell/shell.js` picks two who hold land (Assyrians and Babans, or Babylonians and Adiabene, the two pairs Vassalia itself draws for Ur) and one who only sits at the table, and keeps them in the session as `cast`. A session without `cast`, or either game without the other, keeps its own rivals. To switch it off, take `cast: true` out of `shell/places.js`.

- Agora: `dress()` in `link/agora.js` names the three seats when `foes` is set, before a creature is dealt. A saved match comes back as it was.
- Vassalia: `newGame` in `link/vassalia.js` is asked again until its pair is the cast's.
- You beat a rival with land: it loses 1 of its largest good (once a turn, not while you lead by 3). It beats you twice with no win: it gains 1. It is knocked out: its own next attack does not come and its capital loses 1 army. You take a province from it: it loses 5 health at the table, twice a match, never below 1.
- Nobody in the cast may also be an adviser in Vassalia's Iraq. Hammurabi, Gilgamesh and Nebuchadnezzar are, so Babylon has Nabopolassar and Uruk has Enmerkar.
- `tests/link/rivals.mjs` checks all of it in the real pages.

## Where notices may stand

Every notice in the three games, and Concord's own, follows one rule in `link/clear.js`: it may only stand on open ground. Just before a notice is painted, the panels, buttons, cards and numbers on screen are measured, the empty space between them is worked out, and the notice goes to the free spot nearest to where the game wanted it. It is measured again whenever the screen changes, so new frames or a new window size need no change here. If nothing fits, the notice is made smaller, and then waits. A few that must be seen at once (the tide, a hint you asked for, a Yew lesson) may stand on an open panel instead, but not on the buttons outside it.

- **A new notice:** add its selector to `notes`. **A new panel or button:** add it to `keep`.
- Its looks belong to `look/`. Leave `top`, `left`, `right`, `bottom` and centring transforms to `clear.css`.
- `node tests/clear.mjs` fires every notice at once at every size and asks the browser what is really on top of each button.
- `clear.css` also puts Vassalia's narrow window right: at 860 px or less its province card used to cover End turn.

## What would break it

- **Vassalia** renames `newGame`, `runTurn`, `beginTurn`, `bonuses`, `renderCouncilStrip`, `renderTreasury`, `doClaim`, `doAttack`, `doMarket`, `scoreOf`, `produce` or `finish`, or moves `js/flourish.js`.
- **Agora** renames `#traits`, `#tools`, `#shopbar`, `.bond` or `data-bond`: the traits list and the short row of buttons go back to Agora's own, or lose their words.
- **Agora** renames its Fight button (`#shopbar [data-a="fight"]`) or its philosopher cards (`.sage`), stops setting `foes` on a new match, or stops moving `round` on just before it deals the shop.
- **Yew** stops setting `window.Yew.b`.

`tests/link/sessions.mjs` and `tests/link/wall.mjs` play whole sessions, and `meet.mjs` and `guests.mjs` try the meeting points and the philosophers. Between them they would show any of these. The small changes that would make each game safe to link are in `patches/`.

## Saves

- A linked game never touches the save of the same game played on its own page. It has its own copy under `concord.<session>.save.`
- Vassalia is saved every turn and picks up where it was. **Agora and Yew do not save a match in play,** so closing one of those windows loses that match. The land, and everything already sent, is kept.
- Agora's own record of matches won is written for real, so a win here counts there. Its locks run exactly as on its own page.

## Browsers

| | |
|---|---|
| Chrome | Works, tested in Chromium: side by side, one large, separate windows |
| Safari | **Not tested.** There was no Safari here. Safari slows windows it thinks are hidden, so a covered game may lag |
| Phone | The title page works at phone size, and games show one at a time. Tested only as a small window on a computer, not on a phone |
| Two browsers, two profiles, or a private window beside a normal one | Cannot work. They do not share storage |

A game reloaded with the browser's own button comes back **without** its link, because the address is the game's own. Concord's page notices and offers to bring it back.

## The first encounter

`link/first.js` runs before Agora's own scripts, on the first encounter's page only, for a player who has not opened the Saga. It answers Agora's check once and stores nothing. It then sends the ways out to Agora's title. Encounters 2 to 6 and Agora's own pages are not touched. Test: `tests/link/first.mjs`.
