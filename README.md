# Concord

One story, played across three games side by side: [Vassalia](https://woeman.github.io/Anatolia/), [Agora](https://woeman.github.io/Agora/) and [Yew](https://woeman.github.io/yew/). What happens in one changes the others. Each game still works on its own.

Work in progress. [STATUS.md](STATUS.md) says what works today and what does not.

**ChatGPT, Grok or another assistant?** Start with [AI-GUIDE.md](AI-GUIDE.md).

## Running it

Clone the three games beside this folder (Vassalia is `woeman/Anatolia`; Yew must be on its `gh-pages` branch), then:

    node tools/serve.mjs

Open http://127.0.0.1:8100/concord/. Everything comes from one address, as it does on the live site, because that is what lets the games hear each other. There is no build step.

Add `?watch=1` to see two of the games play themselves. The bare [lab](lab/) page shows every message that passes between them.

## Folders

Each folder has one owner, so that two people never edit the same file.

| Folder | What it holds | Owner |
|---|---|---|
| `index.html`, `shell/` | Concord’s own page and the layouts | Link and shell |
| `play/`, `link/` | The door into each game, and what crosses between them | Link and shell |
| `council/`, `tests/council.mjs`, `tests/link/council.mjs` | The Hint Council of match 1 | Link and shell |
| `lab/` | A bare page that shows the live events of each game | Link and shell |
| `patches/` | The smallest change each real game would need | Link and shell |
| `tools/`, `tests/link/` | The local server and the link's tests | Link and shell |
| `DESIGN.md`, `STORY.md`, `story/` | The design and the story | Design and story |
| `maps/iran/`, `docs/MAPS.md`, `tests/iran/` | Iran for Vassalia, and the map format | Iran |
| `maps/tigris/` | The headwaters of the Tigris for Vassalia | Link and shell |
| `guide/`, `docs/UI-BRIEF.md`, `tests/guide/` | The opening, the briefs and the guide | Guide |
| `link/score*`, `tests/link/score.mjs` | The one music for every window | Sound |
| sounds/, tests/sounds.mjs | The sounds of fights, from real recordings | Sound |
| `guide/goals/`, `shell/ribbon.js`, `link/words.js`, `link/sages.js` | What each game asks of you, the line over each window, the philosophers in one word | Goals |
| `maps/marshes/` | The southern marshes for Vassalia | Marshes |
| `yew-short/`, `docs/YEW-SHORT.md` | The short Yew battles | Yew |
| `maps/saudi/`, `tests/saudi/` | Saudi Arabia for Vassalia | Saudi Arabia |
| `yew-mideast/`, `docs/YEW-MIDEAST.md`, `tests/yew/` | The Ishtar Gate battle for Yew | Yew |
| `AI-GUIDE.md`, `helpers/` | The guide for ChatGPT and Grok, their job sheets, the pictures they work from, and the inbox for what they make | Link and shell |
| `STATUS.md`, `DECISIONS.md`, `README.md`, `ART-WANTED.md`, `docs/LINK.md`, `docs/OFFLINE.md` | Shared pages | Link and shell only |

Work on a branch and leave notes for the shared pages in a `NOTES.md` inside your own folder. The lead checks each branch in a browser and brings it into `main`.

## Credits

- The headwaters: provinces, borders, lakes and rivers from [Natural Earth](https://www.naturalearthdata.com/), public domain.
- A few animals and one oil pump are free models from Meshy's community, marked CC0 there. Each is listed with its author in `maps/marshes/SOURCES.md` and `docs/YEW-SHORT.md`. No credits were spent.
- Iran: province borders © OpenStreetMap contributors, by way of [geoBoundaries](https://www.geoboundaries.org/), under the Open Database License 1.0. The grid in `maps/iran/map.js` is offered under the same licence. Coasts and neighbours: Natural Earth, public domain.
- Lettering: Cinzel, Cormorant Garamond, Forum and Alegreya Sans, SIL Open Font License (`shell/fonts/`).
- The river map on the title page is drawn by hand from the courses of the real rivers, and is simplified.
