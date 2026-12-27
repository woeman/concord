# Maps for Vassalia

How a Vassalia map is stored, and how Concord adds one without touching the live game. Worked out from `woeman/Anatolia` at commit `3f924cf` (`js/maps.js`, `js/engine.js`), by reading the code and by checking all eight of its maps with a script.

## 1. Two files for each map

| File | Holds | Runs |
|---|---|---|
| `maps/<name>/map.js` | The map: `MAPS.<id>`, with the same keys as `MAPS.irq`, and nothing else | after `js/roster.js`, before `js/engine.js` |
| `maps/<name>/look.js` | How it looks and plays: quick-game numbers, land colours, arms, sights, story cards | after `js/ui.js` and `js/easy-rules.js`, before `js/easy.js` |

Both are plain scripts. `MAPS`, `THEMES`, `EASY_RULES` and the rest are top-level `const`s in the game's page. A plain script added to that page can use them by name, but they are not on `window`, and a module can't see them.

`map.js` alone gives a game that works, with Turkey's colours and drawn fallbacks. `look.js` checks that each table exists before it adds to it, so the bot tests can run both files without a page.

Why the order matters:

- `js/ui.js` reads the last used map as it loads, so `MAPS` must be complete by then.
- `js/easy.js` handles `?easy=<id>` and `?watch=<id>` 300 ms after it loads. A map added later than that is missed, and the game opens Iraq instead.

Map ids in use: `tur irq chn usa jpn irl gbr pak`. Concord adds `irn` (Iran), `sau` (Saudi Arabia) and `tig` (the headwaters of the Tigris).

**Saves.** A page that adds a map must keep its saves apart from the real game's. The quick game has one save slot (`vassalia.easy.v1`) and so does the full game (`anatolia81.v1`), so a game in Iran would replace a saved game in Iraq. The live game ignores a save for a map it doesn't know, so nothing breaks, but the player's old game is gone. `maps/iran/index.html` shows one way: it gives the page its own key names under `concord.`.

## 2. The map object

| Key | What it is |
|---|---|
| `id` | Three letters. House ids are this plus a number: `irn0` to `irn7`. The game relies on that: it picks `id + '0'` as the first choice |
| `name`, `title`, `blurb` | "Iraq", "Mesopotamia 19", one short line |
| `unit`, `units` | "governorate", "governorates" |
| `bots` | Rivals in a normal game: 2 for Iraq's 19 governorates, 3 for every other map |
| `alt` | Heading for the local names, such as "Local name" |
| `W`, `H`, `g` | The grid. See below |
| `reg` | Regions, code to name. Holding all of one is worth 3 points |
| `p` | The provinces. See below |
| `keys` | Three key provinces, as indexes into `p`. Each is worth 3 points and pays double |
| `hl` | Words for the highlands, used in the help: "Kurdistan's mountains" |
| `houses` | Eight houses. See below |
| `gens` | Eight marshals: `[ability, name, bio]` |
| `treas` | Ten treasurers: `[ability, name, bio, idea, short name, world]` |
| `phil` | Ten chancellors, same shape as `treas` |
| `ev` | What happens on a roll of 7. See below |
| `sea` | Pairs of provinces joined by sea, `[[a, b]]`. Both must also list each other in `adj` |

### The grid

`g` is the map as a picture, `W` cells wide and `H` high, north at the top, row by row from the top left. Each cell holds one number:

| Value | Meaning |
|---|---|
| `0` | Sea. The 3D board draws water, waves and ships here |
| `1` to `254` | Province number `value - 1` in `p` |
| `255` | Not in the game: neighbouring countries, drawn blank |

It is run-length encoded as pairs of bytes, `value, count` with a count of 1 to 255, then base64. Runs may cross the end of a row. The counts must add up to exactly `W * H`.

The live maps are 150 to 240 cells on the longer side with a margin of 3 to 8 cells. Degrees of longitude are squeezed by the cosine of the middle latitude, so that shapes look right.

### A province

```js
{ n: 'Fars', r: 'SOU', pr: 'Oranges', res: 'F', h: 0, c: '', a: 'فارس', lx: 130, ly: 150, adj: [3, 7] }
```

| Key | What it is |
|---|---|
| `n` | Name. Must be unique in the map |
| `r` | Region code |
| `pr` | What it is known for, in a word or two. The game looks for words in it to pick scenery (`PROD_FX` in `js/themes.js`): "dates" plants palms, "wheat" fields, "carpets" a town |
| `res` | What it pays: `F` food, `M` materials, `G` gold |
| `h` | `1` for highland: defends at +1, and gets mountains |
| `c` | A code for the plate, or `''` |
| `a` | The local name, or `''` |
| `lx`, `ly` | Where its town, flag and label stand. Must be a cell of that province, well away from its edges |
| `adj` | Neighbours, as indexes. Must run both ways |

In all eight live maps `adj` matches the grid: two provinces are neighbours if any of their cells touch along a side. The exceptions are sea links and one very short border in Turkey.

### A house

```js
{ id: 'irn0', name: 'Achaemenids', cap: 'Fars', col: '#d9a441', dk: '#5c3b0a', blurb: 'One true sentence.' }
```

`cap` is the name of a province. Eight different capitals, spread out: the game picks rivals that start far from each other. A key province may be a capital (Baghdad is), which gives that house a strong start. `col` is the house colour, `dk` a dark version for its banner. The eight colours must be easy to tell apart.

### Abilities

Each seat's ability id decides the rule. The person is only who you see. A map uses each id once.

- `gens`: `alex belisarius alp mehmed pincer momentum castle plunder`
- `treas`: `smith keynes tax ricardo interest malthus catchup granary`, then `hayek friedman`, which need research first
- `phil`: `hobbes codifier locke machiavelli confucius virtue khaldun concord`, then `mill rousseau`, which need research first

The last item, `world`, is `1` for a thinker from outside the country and `0` for one of its own. Rivals lean towards their own. A person whose name matches one already in the game, letter for letter, brings that portrait with them.

### Events

```js
ev: { dis: ['An earthquake shakes', [4, 9]], ban: 'Raiders strike the caravans', har: ['A rich harvest in the north', [1, 2]], tra: ['Caravans travel the Silk Road through', [0, 5, 8]] }
```

The lists are province indexes. The game adds the province names after the words of `dis` and `tra`, so both must read on into a name.

## 3. The look

Everything here is optional.

| Table | From | What to add |
|---|---|---|
| `EASY_RULES.ROUNDS.<id>`, `.HEAD.<id>` | `easy-rules.js` | Rounds in a quick game, and the player's head start. Without them: 12 and 2. Tune both with bot games |
| `THEMES.<id>`, `PROV_LAND.<id>` | `themes.js` | Land for each region and province, building style, accent colours |
| `MOTIFS.<id>`, `SKY.<id>` | `motifs.js` | Line ornaments and skyline for the panels |
| `HERALD.NATION.<id>`, `HERALD.H['House name']` | `heraldry.js` | The shield's frame, and each house's second colour, division and small charges |
| `EMBLEM['Name']` | `art.js` | The small emblem of a house or person. Pick from `GL.keys()` |
| `COVERS.<id>` | `ui.js` | A cover picture. The path is from the game's page, so use a full one |
| `ART_REGISTRY['house:irn0']` and so on | `artwork-registry.js` | Paintings, if there are any |
| `CHRONICLE.<id>` | `chronicle.js` | Historical moments for the full game |
| `VOICES.<id>`, `EVART.<id>` | `voices.js` | Spoken lines and event cards |
| `MUSIC_SETS.<id>` | `music.js` | Which of the game's own tracks to play |
| `ALTN.<id>` | `engine.js` | "Persian name", for the quiz questions |

Four things are private to their files, so they are wrapped instead of added to:

- **Sights** (`sights.js`). Replace `SIGHTS.at`, `SIGHTS.meta` and `SIGHTS.build` with versions that answer for the new map and pass everything else on.
- **3D buildings** (`models3d.js`). `MODELS3D.versions(id, piece)` can answer with another country's pieces, and `MODELS3D.need(id)` must load them.
- **Models of your own.** `maps/iran/build/models/kit.py` is a small sculpting kit for any map: walls with pointed arches, domes, towers, stairs, hills, trees, people and water, covered in drawn surfaces and baked into one painted file each. Write a function that returns a model, run `make.py`, look at the picture it takes, and run `slim.py`. The block headed "the models" in `maps/iran/look.js` loads them, sizes them and stands them on the board.
- **Drawn scene** (`mapArt` in `art.js`). It is a plain function, so it can be replaced by one that knows the new map.
- **The guide's tour** (`guide.js`). There is no way in, so a new map has no guided tour. Quick games don't use it.

The 3D board also has small choices written into the code by map id, such as the clothes of the little people and the shape of the army shields. A new map gets the default there.

## 4. Checks before a map is used

1. `g` decodes to `W * H` cells, and every province has at least 12.
2. Each `lx`, `ly` is inside its own province.
3. `adj` runs both ways, matches the grid, and joins the whole map.
4. Every `cap`, key and event index exists.
5. The abilities are complete, with no repeats.
6. At least 200 bot games finish, and no house wins far more than its share.
7. A game opens in a browser with `?easy=<id>` and `?watch=<id>`, with no errors in the console.

`node tests/iran/check.mjs` does 1 to 5 for any map file, and `node tests/iran/balance.mjs` does 6.

## Frames, tiles and buttons

Vassalia gives each country its own frames, wall tiles and panel colours in `css/`. A new map has none, and its panels turn see-through and hard to read, so it must bring its own:

1. Copy `maps/iran/build/ui-design.mjs`, set the `id`, and redraw the tile, the outlines and the colours.
2. Run `node maps/iran/build/ui.mjs <your design> <your folder>/ui`. It runs copies of Vassalia's own drawing tools and takes under a minute.
3. Copy the "frames, tiles and buttons" block from `maps/iran/look.js`, which hands the pictures and colours to the page.

Check it by opening a province panel and the House drawer: the board must not show through.

## How many bot games

Use 4,000 (`balance.mjs` does by default, in about a minute). At 400 a house can swing by ten points on luck alone.
The quick game seats the first person listed for each office, so put someone who belongs to the country first.
