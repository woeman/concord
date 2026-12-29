# ChatGPT: the four missing maps

Read [AI-GUIDE.md](https://raw.githubusercontent.com/woeman/concord/main/AI-GUIDE.md) first. Its rules apply to everything here.

**Your job:** design the four Vassalia maps that the ten Middle East matches still need: **Yemen, Jordan, Syria and Israel**. Start with **Yemen**, as a trial. Don't start another map until Will says Yemen worked.

**Start with [Step 1](#step-1-the-yemen-look-test), then stop and wait for Will.**

Written 29 December 2026.

---

## 1. What is missing

| Match | Country | People and capital | Map |
|---|---|---|---|
| 1 | Iraq | Sumer, Ur | Live |
| 2 | Turkey | Hittites, Hattusa | First version built. Will hasn't approved the look |
| 3 | Iran | Persia, Susa | Live |
| 4 | Saudi Arabia | Nabataeans, Hegra | Live |
| 5 | Lebanon | Phoenicia, Tyre | First version built. Will hasn't approved the look |
| **6** | **Yemen** | **Sheba, Marib** | **Missing. The trial** |
| 7 | Jordan | Moab, Dhiban | Missing |
| 8 | Syria | Palmyra | Missing |
| 9 | Israel | Ancient Israel and Judah, Megiddo | Missing |
| 10 | Iraq | Babylon | Live as match 5 |

The countries and their order are Will's. The peoples and capitals are suggestions he can change.

**Why Yemen first.** It looks unlike every map we have: green terraces in mist, red cliffs, tower houses and pale desert, all on one board. If the method works here, it will work on the others.

## 2. Who does what

A map is more than a picture. It is a board the game can count on, about 30 small 3D models, a file of words, a set of colours and a decorated frame.

| Part | State | Ordinary ChatGPT | Codex, or Claude |
|---|---|---|---|
| The board: coast, lands, who borders whom | **Done for all four**, as drafts | Check the places, suggest changes | Changes it |
| The look | Missing | **Yes. Step 1** | |
| The words: names, houses, leaders, events | Empty forms ready | **Yes. Step 2** | Runs the check |
| Design sheets for the 3D models | Missing | **Yes. Step 3** | |
| Ground colours, light and frame | Missing | **Yes. Step 4** | Turns them into code |
| The 3D models | Missing | No | **Yes** |
| Joining it to the game, fairness, lag, going live | Missing | No | **Yes, and Will says when** |

**Be honest about this.** A beautiful picture of Yemen is not a playable map. Never tell Will that a map is finished when what exists is a picture. Say "the design is ready to build".

## 3. What to look at first

Ask Will to upload these. Don't rely on opening a picture from a link, and say so if you can't see one. If uploads are limited, the first two are enough for step 1.

| Picture | What it shows |
|---|---|
| [yemen-layout.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/yemen-layout.jpg) | **The real board for Yemen**: every land, river, road and key place. A plan, not the finished look |
| [example-board.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/example-board.jpg) | A whole map in the game (Lebanon), with its frame and buttons |
| [example-city.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/example-city.jpg) | A capital up close: the island city of Tyre |
| [example-land.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/example-land.jpg) | Lands up close (Turkey), with sights standing among fields |
| [example-mountains.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/example-mountains.jpg) | Mountains and woods up close |

Lebanon and Turkey show **how a map is put together**. Will hasn't approved their look, so aim higher than they do, above all in how the models are finished. You can also see live maps in the [game](https://woeman.github.io/concord/).

**What the player sees**
- A thick slab of land on water, tilted and seen from above. Its cut edge shows rock.
- About 30 lands, each with its own ground colour, one or two sights and small houses and trees.
- Round number tiles, flags and name plates. The game draws all of these, so **never paint numbers, names or buttons into the land**, and leave calm open ground in each land for them.
- Most of the time the whole board is on screen, so a sight is perhaps 40 to 100 pixels wide. Its outline and one strong colour are what the player sees.

**Quality Will has asked for:** extremely high. Each match has its own colours and its own land. Dignified and mythic, never cartoony, never blocky. No lag.

---

# The steps

One step at a time. Each ends with files, a handover note, and **a stop**.

## Step 1: the Yemen look test

**This is your first job. Make two things, then stop.**

### 1a. One picture: `yemen-1-look.png`

Wide, 16:9. The whole Yemen board as it should look in the finished game, seen from above at a tilt, with the south nearest the viewer.

- Follow `yemen-layout.jpg` for the coast and for where things stand: the Red Sea on the left, the Gulf of Aden along the bottom, green highlands in the west, the dam and its two gardens in the middle, pale sand in the north-east, the long valley on the far right.
- A picture can't copy the borders exactly. That is fine, because the real board already exists. The picture is for **colour, light, texture and mood**.
- No writing, numbers, buttons, flags or frame.

Use this as the starting prompt, with the two pictures uploaded:

> Create one wide 16:9 picture: concept art for the board of a high-end strategy game, seen from above at a tilt of about 50 degrees, with south nearest the viewer.
>
> Use the first uploaded picture as the plan: keep its coastline, and keep each kind of land where the plan has it. Use the second only to understand the camera, the thick slab of land standing in water, and how small sights stand on the ground. Don't copy the second picture's colours or its writing.
>
> The land is ancient southern Arabia in the time of Sheba. In the west, high mountains cut into hundreds of emerald terraces, with mist lying in the valleys and stone tower houses on the ridges. Along the Red Sea, a hot pale plain with round thatched houses and palms. In the middle, a rust-red gorge closed by a great ancient dam of pale stone and earth, with two huge stone gates, and below it two gardens of deep green, one to the north and one to the south, with the walled city of Marib between them and the desert. In the north-east, pale honey dunes. In the east, a deep cliff-walled valley with a green floor and a cluster of tall mud-brick towers. On the south coast, a dark volcanic headland with an incense harbour.
>
> Light: early morning, low warm sun, blue shade in the valleys, thin threads of frankincense smoke. Realistic painted materials: wet earth, cut limestone, mud brick, basalt, dust. Rich but natural colours. Weighty, simple shapes that can be read when small. Calm open ground between the sights. The sea is deep blue, turning turquoise at the shore.
>
> No text, letters, numbers, labels, borders, flags, icons, people in close-up or modern buildings. Not a cartoon, not a toy, not a photograph from space.

Look hard at the result before you show it. Is the dam in the middle? Is there a north garden and a south garden? Is the west green and the north-east sand? If not, fix that once.

### 1b. One page: `yemen-1-plan.md`

No more than one page:

1. **The look in one sentence.**
2. **Six to eight ground colours** as hex codes, with what each is for.
3. **The five sights** that will make a player remember this map.
4. **What differs from the plan,** and why.
5. **What worries you:** places or facts in the layout that look wrong, each with a source.

### Then stop

Send both with the handover note from the guide, and ask Will only this: **"Is this the Yemen you want? Tell me what to change, or say go on."**

Don't begin step 2 until he answers. If he wants changes, redo this step and add `-v2` to the names.

---

## Step 2: the words

**Make `yemen-words.mjs`.** This is the most useful file you can give, because the game reads it directly.

1. Open the empty form: [yemen-words-start.mjs](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/yemen-words-start.mjs).
2. Open the finished example: [example-lebanon-words.mjs](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/example-lebanon-words.mjs). Match its shape and length, not its content.
3. Replace every `TODO`. **Never change a land's name.** The board uses them letter for letter. To suggest another name, write it in the sources file.
4. Give the whole file, not pieces.

**The rules for each part**

| Part | What to write |
|---|---|
| `blurb` | One line, at most 110 characters |
| `reg` | Five to seven regions. Holding all of one is worth points, so each should be a natural group of neighbours |
| `p`, each land | Region. What it is known for, at most 16 characters. What it pays: `F` food, `M` materials, `G` gold. Highland, `1` or `0`. Its name in its own script. Where it is today |
| `keys` | The three key lands. Already filled in |
| `hl` | Words for the highlands, such as "the white mountain" |
| `houses` | Eight. Name, capital, colour, dark colour, one true sentence of at most 125 characters. **The first is the player's: Sheba, at Marib** |
| `gens` | Eight marshals |
| `treas`, `phil` | Ten treasurers and ten chancellors |
| `ev` | What happens on a roll of 7. The land's name is added after the words in `dis` and `tra`, so both must read on into a name: "An earthquake shakes" + "Sanaa" |
| `sea` | Pairs of lands joined by ship, or `[]` |

**Balance.** Lebanon has 13 lands paying food, 8 materials and 8 gold, with 6 highlands. Turkey has 14, 9 and 10, with 9 highlands. Stay close to that. Spread each kind over the whole board.

**A highland gets the game's own mountains, which can hide a city.** Don't make a capital a highland if its city should be seen.

**"Known for" also picks scenery.** Dates plant palms. Wheat, barley and cotton make fields. Wine makes vines. Goats don't make pasture, but sheep, wool and honey do. Stone, salt and gold make a quarry. Port, trade, cloth and pottery make a town. Frankincense, myrrh and coffee are true to Yemen but match nothing yet, so they get no scenery of their own until the coder adds it.

**House colours.** The eight must be easy to tell apart on green, red and sand.

**Capitals.** Eight different lands, spread across the board, so that no two houses begin side by side if you can help it.

### The people and their powers

Each power below must be used once. Match the person to the power: that is where the history teaches without a lesson. A person can be from outside the land. For `treas` and `phil`, mark them with `1` as the last item.

| Marshal | In the game |
|---|---|
| `alex` | +1 to every attack |
| `belisarius` | +1 to every defence in settled land |
| `alp` | Raising an army costs no gold |
| `mehmed` | +2 against capitals and key lands |
| `pincer` | +1 when two of your lands border the target |
| `momentum` | An army that captures can attack again |
| `castle` | +2 to defend your capitals and key lands |
| `plunder` | Each capture carries off 3 goods |

| Treasurer | In the game |
|---|---|
| `smith` | Cheaper swaps, more from each pact |
| `ricardo` | Markets pay more and cost less |
| `malthus` | Settling costs less food, but a 7 costs you food |
| `keynes` | A coin when a roll pays you nothing |
| `tax` | Gold for every 6 lands |
| `granary` | Raiders never take your stores |
| `interest` | Gold each turn, more if you have saved |
| `catchup` | Helps you with what you are short of, unless you lead |
| `hayek` (later) | Gold for every 3 markets |
| `friedman` (later) | Easier loans |

| Chancellor | In the game |
|---|---|
| `hobbes` | Conquests settle fast, and armies cost food |
| `locke` | Markets pay more, and conquests settle slowly |
| `confucius` | No revolts and better pacts, but settling costs gold |
| `machiavelli` | Loot from captures, and conquests settle slowly |
| `khaldun` | Stronger while your realm is small |
| `concord` | Pacts last longer and are accepted more often |
| `codifier` | Influence each turn, but new land costs more |
| `virtue` | Food and influence each turn, but weaker attacks |
| `mill` (later) | More influence and research |
| `rousseau` (later) | New land starts with 2 armies |

If you can't find a fitting local person, use the thinker the power is named after, as the Lebanon file does. That beats a weak match.

**Never use:** a prophet or holy figure, a companion of the Prophet, a living person, a present-day politician, or anyone known mainly for killing people over their faith. The Queen of Sheba belongs to living scripture, so she is not a leader, a card or a figure.

### Leads for Yemen, not checked

These come from general knowledge. Find a source for each before you use it, and drop any that don't stand up.

- **Houses:** Sabaeans at Marib, Minaeans at Qarnaw, Qatabanians at Timna, Hadramites at Shabwa, Himyarites at Zafar, Ziyadids at Zabid, Sulayhids at Haraz, Rasulids at Taizz. They come from different centuries. That is normal in this game, and each sentence gives its date.
- **People:** Karib'il Watar and his long inscription at Sirwah; Sumuhu'ali Yanuf, named on the dam; Shammar Yahri'sh of Himyar; Abraha, who recorded repairs to the dam; Queen Arwa al-Sulayhi; al-Hamdani, the geographer; Nashwan al-Himyari, the scholar.
- **To check:** whether *Abyan* and *Yasran* were the names of the north and south gardens, and which was which. The layout has Abyan in the north.

### Also make `yemen-sources.md`

For every house, person, product and claim: the claim, a link, and **on record**, **tradition** or **not checked**. Prefer museums, UNESCO, universities and published inscriptions.

**Then stop.** Send both files and list anything you couldn't check.

---

## Step 3: design sheets for the models

The builder sculpts each model with code from your sheet. **There is no button that turns a picture into a model here**, so clear shapes and proportions matter more than painterly detail.

### What each sheet shows

One wide 16:9 picture per model, on a plain mid-grey background:

- **Large, on the left:** the model on its own small patch of ground, from the front and above, as the game camera sees it.
- **On the right, smaller:** straight from the front, straight from the side, and straight from above.
- **In a corner:** the same model about 80 pixels wide, to prove that it still reads.
- Even light, nothing cut off, no text.

Beside it, a note in this form:

```
MODEL: name, file name and the land it stands on
REAL PLACE: what it is, its date, and a source for its shape
SIZE: width, depth and height compared with its longest side = 1
PARTS: each part, its shape (box, cylinder, cone, arch, stair), its size, how many
LARGER THAN LIFE: what is exaggerated so that it reads when small
MATERIALS: each one, a hex colour, rough or smooth
ONE STRONG COLOUR: what the eye catches first
LIFE: people, animals, smoke, water, and where
NOT KNOWN: what is reconstructed or guessed
```

### Shapes that work

- Thick walls, big doors, few windows. Make doors and people about twice their true size.
- One clear idea for each sight. A dam is a wall, two gates and falling water.
- Buildings whole and in use, as in their own time, unless the ruin is the point.
- A round or uneven patch of ground, never a square tile.
- No thin poles, nets, railings or loose leaves. They flicker and cost speed.
- Weight limit for a whole map: about 700,000 triangles on screen, less than Iran has now. Most sights should need under 15,000, and the capital can have more.

### Yemen's models, in order

**First batch, four sheets, then stop.** If these are right, the rest will be.

| | File | Land | What must come across |
|---|---|---|---|
| 1 | `dam` | The Great Dam | A long bank between red cliffs, a massive stone sluice at each end, water behind it and two channels running out. The hero of the map |
| 2 | `marib` | Marib | A walled city on a mound at the edge of the desert, tall stone and mud-brick houses |
| 3 | `terraces` | Haraz, Hajjah, Shaharah | A steep hill cut into green steps, a tower house on top, mist below |
| 4 | `shibam` | Shibam | A tight block of tall mud-brick towers with white tops, standing out of palms |

**Second batch**

| File | Land | What |
|---|---|---|
| `barran` | Marib | The row of tall square pillars at the temple of Barran |
| `awam` | Yasran Garden | The great oval wall of the Awam temple and its pillared front |
| `sirwah` | Sirwah | A curved temple wall of finely cut stone |
| `baraqish` | Yathill | A walled town with many close-set towers |
| `garden` | Both gardens | Palms above, fruit trees and crops below, thin water channels |
| `shaharah` | Shaharah | A stone arch bridge over a deep split in the mountain |
| `sanaa` | Sanaa | A group of tower houses in brick with white patterned windows |
| `qana` | Qana | A black volcanic headland, a store house and ships loading incense |

**Third batch**

| File | Land | What |
|---|---|---|
| `shabwa` | Shabwa | A walled royal town in the sand, with a tall palace |
| `timna` | Timna | A market square with a carved pillar in it |
| `zabid` | Zabid | A white coastal town. Show the houses and walls, not a mosque |
| `tihama` | Tihama, North Tihama | Round thatched houses with a yard |
| `aden` | Aden | An old crater by the sea with stone water tanks |
| `doan` | Wadi Doan | A village at the foot of a huge flat-topped cliff |
| `incense` | Wadi Doan, Qana | Frankincense trees being cut and the resin gathered |
| `caravan` | Along the road | Loaded camels resting at a well |

**Pieces used all over the board:** two houses, a town, a village, a farm, two forts, a market stall, a stone quarry and a small boat, each in Yemen's own style. Put these on two shared sheets.

### Prompt for a sheet

> A design sheet for one small 3D model in a high-end strategy game. Plain mid-grey background, soft even light. The model is [name]: [what must come across].
>
> Large on the left: the model on its own small, uneven patch of ground, seen from the front and above at about 50 degrees. On the right, smaller and lined up: the same model straight from the front, straight from the side, and straight from above. In the bottom right corner, the same model again, very small.
>
> Realistic materials: [materials and hex colours]. Thick, weighty, simplified shapes, with doors and people about twice their real size. Few parts, a strong outline and one accent of [colour]. Exactly the same building in every view. No text, arrows, labels or numbers.

Pictures often change the building between views. If they disagree, say in the note which view is right.

## Step 4: ground, light and frame

**Make `yemen-4-look.md`** and one picture.

**Ground.** Six or seven kinds of land. For each: a name, two hex colours that mix together, which trees and how many, and how hilly from 0 to 1. Then put every one of the 31 lands in one of them. The trees the game has include olive, broad-leaved, cypress, palm, conifer and poplar.

The layout already suggests these: terrace `#6f9a4f`, cliff `#a9674a`, sand `#e3c48d`, oasis `#8fb548`, coast `#cdbb86`, plateau `#b98d62`. The oasis should be the richest green on the board, because the gardens are the prize.

**Light.** Time of day, where the sun is, its colour, the colour of the shade, how much mist and where. Lebanon has late sun going into the sea. **Yemen should be early morning, with mist in the western valleys,** so the two never look alike.

**Movement.** Three or four small things: smoke, birds, boats and their places. For example, incense smoke at Marib and kites over the cliffs.

**Frame.** One picture, `yemen-4-frame.png`, with these on a plain background:
- a repeating square tile for the walls of panels
- a corner ornament
- a small crest
- a strip of border

Draw them from things southern Arabia made: carved ibex heads in a row, bulls, vine scrolls, the upright letters of its script used as pattern, and alabaster. Dark, rich grounds with one metal. Give the hex colours: metal dark, middle and light, the panel's dark ground, and one accent. Text must be easy to read on the panel colour.

**Don't invent readable inscriptions.** If you use real letters, spell a real word and give its source.

**Then stop.**

## Step 5: hand it over to be built

**Make `yemen-5-handover.md`:** the list of files, what Will said yes to and when, what is still a guess, and the order to build in: the dam first. After this a coder can start.

---

## Files and where they go

| Step | Files |
|---|---|
| 1 | `yemen-1-look.png`, `yemen-1-plan.md` |
| 2 | `yemen-words.mjs`, `yemen-sources.md` |
| 3 | `yemen-3-<model>.png`, `yemen-3-<model>.md` |
| 4 | `yemen-4-look.md`, `yemen-4-frame.png` |
| 5 | `yemen-5-handover.md` |

They go in [helpers/inbox/maps](https://github.com/woeman/concord/upload/main/helpers/inbox/maps). If you can't save there, give them as downloads and Will can add them, or he can drop them in the Claude project chat. The repository is public.

Free plans limit uploads and pictures. If you reach the limit, write the notes for the next sheets and carry on with the pictures later. Never fill the gap with a rushed picture.

---

# The three maps after Yemen

Only when Will says so. The steps are the same, with the country's name in the file names. Each has a plan picture, a board and an empty form.

| | Plan | Form | Board |
|---|---|---|---|
| Jordan | [picture](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/jordan-layout.jpg) | [words](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/jordan-words-start.mjs) | [jor.json](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/boards/jor.json) |
| Syria | [picture](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/syria-layout.jpg) | [words](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/syria-words-start.mjs) | [syr.json](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/boards/syr.json) |
| Israel | [picture](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/israel-layout.jpg) | [words](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/israel-words-start.mjs) | [isr.json](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/boards/isr.json) |

Yemen's board is [yem.json](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/boards/yem.json). Every place, river, road and colour for all four is in [layouts.json](https://raw.githubusercontent.com/woeman/concord/main/helpers/maps/layouts.json).

### Jordan: Moab, at Dhiban
- **Look:** flat-topped limestone cut by gorges full of blue shadow, a wheat plateau, rose rock in the south, and one white road running the whole length.
- **Key lands:** Arnon Gorge, Dhiban, Karak.
- **Hero sights:** the gorge with its road going down and up, Mesha's city, Karak on its ridge, Petra, the red desert of Rum, Azraq's pools.
- **The idea:** one road through many small kingdoms.
- **Watch for:** the board follows today's outline, with Bosra added. Petra must not look like Hegra in the Saudi map. Madaba's floor map is in a working church, so show the craft and not the church.

### Syria: Palmyra
- **Look:** gold columns at dawn, rose desert, one dark green oasis, the slate-coloured Euphrates, silk colours in the caravans.
- **Key lands:** Palmyra, Emesa, Dura-Europos.
- **Hero sights:** the Great Colonnade and arch, the temple of Bel whole again, tower tombs, Dura on its cliff, Apamea's columns, the water wheels at Hama, Bosra's theatre.
- **The idea:** a city that lives because of one spring and two roads.
- **Watch for:** Palmyra was badly damaged in 2015. Show it whole, with respect, and never as a ruin to fight over. The board follows today's outline. *Bostra* here and *Bosra* on the Jordan map are the same city, so choose one spelling.

### Israel: ancient Israel and Judah, at Megiddo
- **Look:** silver olives, almond blossom, honey limestone, dark red earth in the valley, white desert falling to a pale salt sea.
- **Key lands:** Megiddo, Hazor, Lachish.
- **Hero sights:** Megiddo's gate and the tunnel to its spring, Hazor's pillared hall, Lachish on its hill, Dor's harbour, the fort at Arad, olive presses.
- **The idea:** what the ground remembers.
- **Watch for:** landscapes, ancient towns and finds from the ground only. **No border of today, no holy place, no prophet or king of scripture as a leader.** Jerusalem is a name on the map and not a piece. The board's edge is the coast, the Jordan and the desert. Send Will the list of eight houses and all the leaders before writing the file.

---

# For Codex, or whoever writes the code

Only when Will asks for it by name, and only after he has approved steps 1 to 4.

OpenAI's [pricing page](https://openai.com/chatgpt/pricing/) lists "limited Codex access on desktop" for free accounts (checked 29 December 2026). On a desktop, Codex works on Will's own computer. **Will's rule is no tests on his Mac.** So there, write files and run only the small words check below. Don't run the game, Blender or the fairness test unless he says yes that day.

**Rules**
- Branch from `main`: `chatgpt/map-yemen`. Work only in a new folder, `maps/yemen/`.
- Don't add the map to any list the live game reads (`play/door.js`, `shell/places.js`, `maps/light.js`, `maps/alive.js`). Write those lines in `maps/yemen/NOTES.md` for whoever joins it in.
- Open one pull request and stop. Never merge.
- Never change `woeman/Anatolia`, which is the game itself.

**Read first**
- [docs/MAPS.md](https://raw.githubusercontent.com/woeman/concord/main/docs/MAPS.md): how a map is stored, every table, and the checks.
- The map to copy is Lebanon, on the branch `claude/project-thread-jerx67`: [folder](https://github.com/woeman/concord/tree/claude/project-thread-jerx67/maps/phoenicia), [notes](https://raw.githubusercontent.com/woeman/concord/claude/project-thread-jerx67/maps/phoenicia/NOTES.md), [look.js](https://raw.githubusercontent.com/woeman/concord/claude/project-thread-jerx67/maps/phoenicia/look.js), [ui-design.mjs](https://raw.githubusercontent.com/woeman/concord/claude/project-thread-jerx67/maps/phoenicia/build/ui-design.mjs), [models](https://github.com/woeman/concord/tree/claude/project-thread-jerx67/maps/phoenicia/build/models). Copy files out of it. **Don't merge that branch.** Its maps wait for Will.

**The order**
1. Check the words. Needs only Node:
   `node helpers/maps/check-words.mjs helpers/inbox/maps/yemen-words.mjs helpers/maps/boards/yem.json`
2. Make the map file, after making the folder `maps/yemen/`:
   `node maps/iran/build/make.mjs helpers/inbox/maps/yemen-words.mjs helpers/maps/boards/yem.json maps/yemen/map.js "Sheba, for Vassalia"`
3. Copy Lebanon's `index.html` and `look.js`. Change the id `phe` to `yem` everywhere, then the ground, colours, arms, ornaments, drawn scene and sights.
4. Draw the frame: `node maps/iran/build/ui.mjs maps/yemen/build/ui-design.mjs maps/yemen/ui`
5. Sculpt the models with `bpy`, copying Lebanon's `build/models`. Look at each one close up.
6. Check it with Vassalia cloned beside Concord:
   `node tests/iran/check.mjs maps/yemen/map.js yem` and `node tests/iran/balance.mjs maps/yemen/map.js yem 4000`
7. Count the triangles and draws, and compare with Iran: 844,000 and 236.

**Traps we have already met**
- The game doesn't draw faces that point the wrong way, though Blender's preview does.
- Two flat faces in the same place bake black.
- `landmark: 'none'` in `THEMES` draws a small American Capitol beside big towns. Use `'ziggurat'`, as Lebanon does.
- Neighbouring countries turn into sea unless `beyond()` in `look.js` carries the land on. Saudi Arabia and Oman must be land.
- Panels turn see-through without their own frame pictures.
- Wadis, rivers and roads are drawn in `look.js`. They are not in the board file.

**Fairness on Yemen.** All three key lands sit together beside Marib, the player's own capital. A trial of 1,500 games with stand-in words and the eight suggested capitals was fair: the strongest house won 1.23 times its share, and Sheba won 19% where even is 25%. In the quick game a player following the hints won 91% as Sheba, which is too easy (Lebanon is 63%), so lower the head start. Run it again with the real words, because what each land pays changes it.

**What has been checked.** All four boards passed the game's own board test on 29 December 2026 with stand-in words: every land in one piece, every border running both ways, nothing cut off. Fairness has been tried only for Yemen, and whether every place is right has not been checked.

---

## Before you hand over any step

- Is it this map, and could it be mistaken for Lebanon, Saudi Arabia or Iran?
- Does it follow the plan picture?
- Does every sight read at 80 pixels wide?
- Has every fact got a source or a "not checked"?
- Is there any writing, flag, border of today or holy place that shouldn't be there?
- Have you said plainly what is a picture and what can be played?
- Did you stop where the step says stop?
