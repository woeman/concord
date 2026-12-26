# Concord

One story, played across three games side by side: [Vassalia](https://woeman.github.io/Anatolia/), [Agora](https://woeman.github.io/agora/) and [Yew](https://woeman.github.io/yew/). What happens in one changes the others. Each game still works on its own.

Work in progress. See [STATUS.md](STATUS.md) for what works today.

## Running it

Clone the three games beside this folder (Vassalia is `woeman/Anatolia`; Yew must be on its `gh-pages` branch), then:

    node tools/serve.mjs

Open http://127.0.0.1:8100/concord/. Everything comes from one address, as it does on the live site, because that is what lets the games hear each other. There is no build step.

## Folders

Each folder has one owner, so that two people never edit the same file.

| Folder | What it holds | Owner |
|---|---|---|
| `index.html`, `shell/` | Concord’s own page and the layouts | Link and shell |
| `play/`, `link/` | The door into each game, and what crosses between them | Link and shell |
| `lab/` | A bare page that shows the live events of each game | Link and shell |
| `games/` | Patched copies of game files, only where a hook is needed | Link and shell |
| `patches/` | The smallest change each real game would need | Link and shell |
| `tools/`, `tests/link/` | The local server and the link's tests | Link and shell |
| `DESIGN.md`, `STORY.md`, `story/` | The design and the story | Design and story |
| `maps/iran/`, `docs/MAPS.md`, `tests/iran/` | Iran for Vassalia, and the map format | Iran |
| `maps/saudi/`, `tests/saudi/` | Saudi Arabia for Vassalia | Saudi Arabia |
| `yew-mideast/`, `docs/YEW-MIDEAST.md`, `tests/yew/` | The Ishtar Gate battle for Yew | Yew |
| `STATUS.md`, `DECISIONS.md`, `README.md`, `ART-WANTED.md`, `docs/LINK.md`, `docs/OFFLINE.md` | Shared pages | Link and shell only |

Work on a branch and leave notes for the shared pages in a `NOTES.md` inside your own folder. The lead checks each branch in a browser and brings it into `main`.
