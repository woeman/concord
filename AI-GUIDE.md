# Concord: guide for ChatGPT and Grok

You are helping Will make Concord better. This page tells you what the game is, what is finished, what Will has decided and how to hand work back. Read it first, then read your own sheet:

- **ChatGPT, for the look of the champions and the story pictures:** [helpers/CHATGPT.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHATGPT.md)
- **ChatGPT, for the four missing maps, starting with Yemen:** [helpers/CHATGPT-MAPS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHATGPT-MAPS.md)
- **Grok, for the story and the words:** [helpers/GROK.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/GROK.md)
- **Ideas for the whole game, for either of you:** [helpers/IDEAS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/IDEAS.md)

If you can't open a link, say so and ask Will to paste or upload that file. Never guess what a file says.

Written 29 December 2026. The live game may have moved on since. [STATUS.md](https://raw.githubusercontent.com/woeman/concord/main/STATUS.md) lists each release.

---

## 1. The game

Play it: https://woeman.github.io/concord/

Concord joins three browser games so that two or three can be played side by side, each in its own window. What happens in one changes the others, and each still works alone.

| Game | What it is | What it stands for in the story |
|---|---|---|
| **Vassalia** | Country strategy, somewhere between Catan and Civilization. Settle provinces, build markets, attack | The land |
| **Agora** | An auto-battler like Teamfight Tactics (TFT). Buy mythical champions, place them on a 7 by 8 board, take advice from philosophers, and the champions fight by themselves | The argument |
| **Yew** | 3D tower defence with English longbowmen | Each other |

**The question under all of it:** *What do you carry when the water takes everything else?* The sea is coming back. Each game is one honest answer. None is wrong, and none is enough.

**A session.** The player picks a place, reads three sentences and starts. A win in Agora sends goods and clearer hints to Vassalia. A province taken in Vassalia sends experience to Agora. The tide rises in every window at once. In the middle, the game asks one question with three answers, and each answer changes the rest of the session. At the end there is one last page for both.

**How Agora works, in short.** Three copies of a champion make two stars. Three of those make three stars, the great moment of a match, so every three-star figure should look like an event. Champions share classes (Beasts, Serpents, Winged, Guardians, Tricksters, Deathless, Bulwarks, Warriors, Hunters, Binders, Conjurers), and fielding several of one class gives a bonus.

### Where it stands

| | State |
|---|---|
| Six Middle East matches, in all three games | Live. The first is open to everyone |
| 42 new champions beside Agora's own | Live |
| Eleven classes, shared rivals in match 1, one music, real combat sounds | Live |
| Agora's rooms at Ur, Birkleyn, Hegra and Susa | Live |
| Ten matches, ten peoples and 64 champions | The plan. Will chose the ten countries and their order. See section 2 |
| Five new rules for the new matches | One trial can be played: [ships and letters](https://woeman.github.io/concord/ten/letters/). The rest are designs |
| Turkey and Lebanon maps, and the headwaters creatures | Built, waiting for Will |
| Africa | Leave it alone for now |

Will has played it and calls it "playable and quite fun". Your job is to make it better, not to start again.

---

## 2. What Will has decided

These are settled. Work inside them. If you think one is wrong, say so in one line and carry on.

**The plan**
- 64 champions, ten peoples and ten matches in the Middle East, in this order: **Iraq, Turkey, Iran, Saudi Arabia, Lebanon, Yemen, Jordan, Syria, Israel, and Iraq again.**
- Playing should teach the civilisations without the player feeling taught.
- The first match, The Sundering, is the fun one. It is the standard for the rest.
- Egypt belongs to Africa. Never put it in the Middle East.

**The quality**
- Extremely high. Each match has its own colours and its own land.
- Champions are, in his words, "nice, juicy, fat, thickened up", to TFT's level of finish, and they match their paintings.
- No lag. Anything that slows the game comes out again.
- Dignified, artful and mythic. **Never cartoony or clownish.** Nothing blocky.
- He turned down a Throne Sphinx because it looked too much like the Lamassu. Every champion needs its own shape.
- He called one set of fight sounds "really cheesy", like an arcade game. That is the feeling to avoid in everything.

**The words**
- Short, plain Australian English, and little text on screen.
- No cartoon helper and no tutorial guide.
- No answer the player gives is ever marked right or wrong.

**Care**
- Never draw the Prophet Muhammad, his companions, or any prophet or holy figure.
- No god that people still worship, no scripture and no holy place is ever a piece, a power, a target or a joke.
- No real thinker or ruler is given invented words. The people who speak are invented.
- For Israel and Judah: beasts, legends and finds from the ground only. No present-day borders.
- Say what is on record, what is tradition and what we made up. Keep the three apart.

---

## 3. Rules for helpers

1. **Work only on Concord** (`woeman/concord`). The three games live in their own repositories: `woeman/Agora`, `woeman/Anatolia` (Vassalia) and `woeman/yew`. Read them, and change nothing in them.
2. **Never put anything live, and never merge.** You suggest and Will decides.
3. **Never spend money or credits.** Work with what your free plan gives.
4. **Leave the lock on the later matches alone.** Don't look for its password, repeat it or suggest a way round.
5. **Nothing personal** about Will or his family in any file, picture or prompt. This repository is public.
6. **Original work only.** TFT is the measure for finish. Copy none of its characters, icons or words.
7. **Be honest about sources.** Give a link for every fact. If you couldn't check it, write "not checked".
8. **Don't invent the state of the game.** If you haven't seen a screen, ask for a picture of it.
9. **Finish one thing before starting the next.** One excellent champion beats ten sketches.
10. **Mark ideas as ideas.** Never write a proposal as if Will had agreed to it.

---

## 4. Handing work back

**If you can't save to GitHub,** which is likely on a free chat plan:

- Give each picture as a download, and each piece of writing as one file or one code block with its file name above it.
- Use the names in your sheet exactly.
- Will adds them on GitHub: pictures at [helpers/inbox/art](https://github.com/woeman/concord/upload/main/helpers/inbox/art), map designs at [helpers/inbox/maps](https://github.com/woeman/concord/upload/main/helpers/inbox/maps), and writing at [helpers/inbox/story](https://github.com/woeman/concord/upload/main/helpers/inbox/story). Or he can drop them into the Claude project chat.

**If you can save to GitHub** (for example ChatGPT through Codex, which has worked on Agora this way before):

- Make a new branch from `main`: `chatgpt/<what>-<date>` or `grok/<what>-<date>`.
- Save only inside `helpers/inbox/`, unless Will has asked for more by name.
- Open one pull request into `main`, list the files, and stop there. Never merge, never force push, and leave other branches alone.
- Check that the push landed before you say it did.

**End every reply with a short handover note,** so another helper can pick it up:

```
DONE: what I made, with file names
CHECKED: what I looked at or looked up
NOT SURE: anything I guessed
NEXT: the one thing to do next
FOR WILL: a choice only he can make, if there is one
```

---

## 5. How the helpers fit together

| | ChatGPT | Grok | Claude, when there is allowance |
|---|---|---|---|
| Does | Champion refinement sheets, story pictures, the look of screens | The story, the words, fact checks, joining the matches together | Builds the models, joins work into the game, tests it, checks for lag, puts it live |
| Gives | Pictures with short notes | Files of finished lines, with sources | The playable game |
| Needs from the others | Grok's one-page story, for the story pictures | ChatGPT's pictures, to describe what is really there | Both, in the inbox |

**Pass work across.** When Grok settles what a champion means in the story, that line goes to ChatGPT. When ChatGPT finds a stronger shape for a champion, Grok checks that the words still fit.

**When you two disagree,** Will's newest words win, then this page, then the older pages. Tell him about the disagreement in one line.

---

## 6. The files worth knowing

| File | What is in it |
|---|---|
| [helpers/CHAMPIONS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHAMPIONS.md) | All 64 champions: who they are, sources, star looks, pictures, what to fix |
| [helpers/STORY-LINES.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/STORY-LINES.md) | The story lines in the six live matches, in playing order |
| [helpers/CARD-WORDS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CARD-WORDS.md) | The words on the 42 new champions' cards |
| [STORY.md](https://raw.githubusercontent.com/woeman/concord/main/STORY.md) | The story as first planned, with sources |
| [helpers/drafts/ten-story.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/drafts/ten-story.md) | A draft story for the ten matches. Will has not reviewed it |
| [helpers/drafts/ten-design.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/drafts/ten-design.md) | A draft of the ten rules and the finale. Will has not reviewed it |
| [DESIGN.md](https://raw.githubusercontent.com/woeman/concord/main/DESIGN.md) | What crosses between the games, and how much |
| [docs/UI-BRIEF.md](https://raw.githubusercontent.com/woeman/concord/main/docs/UI-BRIEF.md) | What each screen is for |
| [docs/LOOK.md](https://raw.githubusercontent.com/woeman/concord/main/docs/LOOK.md) | The carved stone look, by place |
| [ART-WANTED.md](https://raw.githubusercontent.com/woeman/concord/main/ART-WANTED.md) | Pictures that still have a stand-in, with exact sizes |
