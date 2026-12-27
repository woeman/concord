# Notes for the lead

- New folder `guide/` (opening, brief, guide), `docs/UI-BRIEF.md`, `tests/guide/`. The README folder table needs a row for them.
- Hooks: `index.html` (a stylesheet, two buttons), `shell/shell.css` (one more column in the strip), `shell/shell.js` (the brief before `begin()`, `guide.sit`, `guide.note`, Alt and 0, one line on the ending), `link/early.js` (Alt and 0 passes through).
- The picture is `shell/flood/flood.js`: `close({at})` glides in on one place and `close(null)` goes back; `spot('agora')` is where a game's own lamp floats on the page.
- New keys: `concord.first` (land, argument, others, or none if skipped) and `concord.<session>.log` (what crossed, newest 60). Both start with Concord's own word. The log is tidied away with its session.
- Any test that starts from a fresh browser now meets the opening first. Set `concord.first`, and press `#scene [data-begin]` after `#set`. `tests/link/keep.mjs` is changed to match.
- After a change to `link/links.js`, run `node tests/guide/words.mjs`. It fails if the guide has no words for a row.
- `?watch=1` skips the opening and the brief.
