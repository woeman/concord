# Ships and letters: the trial

Open `ten/letters/` to play it. Nothing links there, and only a match opened from that page has ships in it (`letters=1` in `play/door.js`). It is Agora's quick game with 60 health, on the usual creatures and court. Tyre's own creatures, court and map are not in it.

- `letters.js`: letters, words, ports and every number.
- `rules.js`: stands in for Agora's `rules.js` through the page's import map, passes everything on, and adds the ship and the words. Agora's own chance is never touched.
- `harbour.mjs`, `harbour.css`: the plaque and the chart. `coast.js` is Natural Earth's coastline.
- `trial/`: scripted fights and matches.

**Measured.** 300 scripted matches a row, the same careful player each time, give or take about 5 in 100.

| | Wins |
|---|---|
| Agora without ships | 75% |
| Ships there, but never sent | 58% |
| Always Kition | 81% |
| Always Carthage | 82% |
| Always Gadir | 88% |
| Whichever port helps most | 87% |

In 200 fights at each stage, a word turns an even fight into about 6 in 10, and Melqart into about 8 in 10.

**Not done.** No person has played it. Not tried in Safari. No sound of its own. When two rivals fight each other out of sight, neither uses a word. Balance is for today's 24 creatures, not the coming 64.
