# The scenes at the start of a match

What each game asks of you, shown before it is said. `goals.js` lays one carved panel over each window while the games load
beneath. The first time, they play in turn, then a falcon carries one real row of `link/links.js` across. After that they play
together, about six seconds. Any click or key goes on; Skip or Escape goes straight to the match. The guide's first page plays
them again. With reduced motion there are stills. A session that is gone back to, and `?watch=1`, show none.

When Yew is at the table its scene says it runs in real time, and the other panels go dark and wait.

- **Words**: all in `link/words.js`. Will has not settled the verbs or the philosophers' words. "Untouched" promises more than
  Al-Ghazali gives (6% of blows, or 12%); "Elusive" would be exact.
- **Films**: silent WebM, 1080 square (560 by 840 for the philosophers), with the last picture beside each as WebP. They are
  films and not live 3D because the games share this page's processor while they load.
- **Making them again** (`build/`): start `node tools/serve.mjs`, then
  `node lands.mjs /tmp/g && python3 maps.py /tmp/g`, then `node render.mjs /tmp/g take-1 outlast hold faster`.
  `--still 2.5` makes a picture of one moment instead, which takes seconds. A whole film takes two to ten minutes without a graphics card.
- `relief.js` is the carver: it takes the depth of figures standing in a flat scene, presses it into stone, and lights that with
  one lamp. `take.js`, `outlast.js`, `hold.js` and `sages.js` are the scenes. The maps are Vassalia's own provinces, the beasts
  are Agora's models with Agora's own movements, the archers and horsemen are Yew's. Nothing was bought or generated for them.
- What the philosophers' films show is the larger gift at its true size: the gold ring closes a quarter sooner.
- **Test**: `node tests/guide/goals.mjs [folder]`, with `GAMES=vassalia,agora,yew` for three, `ONLY=scenes` or `ONLY=cards`.
