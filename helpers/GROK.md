# Grok: one story through three games

Read [AI-GUIDE.md](https://raw.githubusercontent.com/woeman/concord/main/AI-GUIDE.md) first. Its rules apply to everything here.

**Your job:** make the story hold together, so that a player who plays all three games side by side feels one tale and wants to know what comes next. Then write the lines that do it.

**Read these, in this order:**

1. [helpers/STORY-LINES.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/STORY-LINES.md): the story lines players see today, in playing order.
2. [STORY.md](https://raw.githubusercontent.com/woeman/concord/main/STORY.md): the story as planned, with sources.
3. [helpers/drafts/ten-story.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/drafts/ten-story.md): a draft for the ten matches. Will has not reviewed it, so treat it as a strong suggestion.
4. [helpers/CHAMPIONS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHAMPIONS.md) and [helpers/CARD-WORDS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CARD-WORDS.md): the champions, and the notes on their cards.

If you can't open one, ask Will to paste it. They are long, so take one job at a time.

---

## 1. What the story is

The sea is coming back. It has done this before. Everyone it reaches must answer: **what do you carry when the water takes everything else?**

- The houses of **Vassalia** say: the land.
- The keepers of **Agora** say: the argument.
- The archers of **Yew** say: each other.

**The people who carry it**

| Who | What they are | How they sound |
|---|---|---|
| **The Under-Scribe** | Third class. Appointed to write down whatever is lost to the sea. Invented | Dry, exact, kind underneath. He counts things. He never explains the rules and never praises you |
| **Hob Attwell** | Captain of twenty English archers who walked behind Edward I's real embassy to Persia in 1292 and got lost. Invented | Very short sentences. Has never lost a man and is frightened of it |
| **Madam** | A white gyrfalcon, a king's gift, who slipped her leash. The archers followed her. She lands wherever the water is about to break in | Says nothing. Does as she likes |
| **The Other You** | The keeper who made every choice you didn't. Waits at the last match | Barely speaks. They look well |
| **You** | A keeper. Never described | Speaks only through choices |

**The voice.** This is the measure. Match it:

> *Lost so far: one coast, one table, my second-best sandals. Remaining: you. I have put you down in pencil.*

> *Four keepers, one court, and water at the ankles. The philosophers have offered to advise. None of them has offered to bail.*

The joke is in the fact, told straight by someone being practical about something terrible. When the subject is real suffering, he takes his hat off and there is no joke.

---

## 2. What doesn't join up yet

Claude found these while making this guide, by reading the live lines beside the plan. Check each one, find the rest, and start your work from this list.

1. **The archers are nearly strangers.** Hob and Madam are never named anywhere in the game. A player learns that twenty archers "were following a bird" and little more. The warmest part of the story is in a planning file.
2. **The Under-Scribe is never introduced.** He asks the question and writes the endings, and the only account of his job is behind a tap in Agora.
3. **The matches are joined for Agora, and no longer for Concord.** In Agora, something knocks under the floor and the next match is right below it. In Concord the first match is at Ur and the second is in a cave in Turkey, far up the river. The third is in Arabia, but Agora says it is behind the shrine's back wall. A line or two of travel would mend it.
4. **Why are these people together?** Sumerians, Abbasid rulers, medieval philosophers and English archers share one flood. That can be wonderful, but nothing says so. One line could turn it from a puzzle into the point: the water brings back everyone it ever took.
5. **The champions are not in the story.** There are 61 of them on the board, and the scenes name none. Each has a history that touches its place, and nobody mentions it.
6. **The three games can ask the same question in the same match.** Concord asks what you carry out first, and Yew asks what goes in the boat. Said twice, it is weaker. Yew's should be Hob's version of it, or a consequence of the first answer.
7. **The answers are soon forgotten.** Each last page tells your answer back. The next match does not remember it. Only match 6 looks back, and it looks at land.
8. **The end is planned and not told.** Hob keeps a chip of blue glaze from the Ishtar Gate, and an archer at Agincourt wears it 123 years later. It is the best join between the games and players never see it.
9. **The Under-Scribe loses his job after match 6.** In Agora he moves to the Office of Boundaries, ready for Africa. The ten-match plan keeps him at work. Decide where his promotion belongs.
10. **Six matches are live and ten are planned, in a different order.** The live order is Ur, Birkleyn, Hegra, Susa, Babylon, Qurna. The draft for ten is Ur, Hattusa, Susa, Hegra, Tyre, Marib, Dhiban, Palmyra, Megiddo, Babylon. Write so that a line still works if the order moves, or say which order it needs.
11. **One planning file is out of date.** `story/matches.json` gives some answers a different effect from `link/asks.js`. The game uses `link/asks.js`, so trust that one. STORY-LINES.md already does.

---

## 3. The jobs, in order

Do one, hand it over, and wait for Will before the next. Each has a file name.

### Job 1. The story on one page: `story-one-page.md`
At most 500 words. What happens, who it happens to, what changes in them, and how it ends. Give the Under-Scribe, Hob and the player one change each across the ten matches. Then list the five things a player must feel or know, and the match where each one lands.

Offer **two versions** that really differ, and say which you would choose. Will picks. Everything after this rests on it.

### Job 2. The join-up list: `story-fixes.md`
Take section 2, check it, add what you find, and give a fix for each. Smallest first. Use this table:

| Match | Game and moment | Words now | New words | Why |
|---|---|---|---|---|

Quote today's words exactly. Prefer changing one line to adding three. Mark any fix that needs something built, and not only new words.

Agora's own lines can't be changed in Agora. Write a version to show **inside Concord only**, and mark it so.

### Job 3. Hob and Madam arrive: `archers.md`
For each of the six live matches:
- One line before Yew's battle that is Hob's. At most 14 words.
- One line when it is won, and one when it is lost.
- One sign of Madam in each match: where she lands, and what that means.
- What the archers think they are looking at. They are from Herefordshire in 1292 and nobody has explained.

By match 6, a player who skipped everything else should know his name and care about the bird.

### Job 4. The road between matches: `bridges.md`
One bridge between each match and the next, three sentences at most, for the six live matches and then the ten planned ones. Each must carry something across: an object, a debt, a person or a sound. Use the real roads and rivers.

The draft has the Under-Scribe putting one thing in a sack at each stop. Keep that if you agree, and improve it.

### Job 5. The ten scenes: `ten-scenes.md`
The script for the ten matches, starting from the draft. For each: the opening (three sentences at most), the question and its three answers, the line for each answer told back later, the four endings, and "what is true here".

**The question must be a real one.** All three answers should tempt a thoughtful person, and none may be the good one. Say which thinker or story it comes from, and never put invented words in a real person's mouth.

### Job 6. Every champion's place in the story: `champion-threads.md`
One line for each of the 64: why is this creature here, in this flood? Then:
- **Three pairs in each people** who should react to each other, with the fact that joins them. Kulullu, Ugallu, Lamashtu and Pazuzu are all from Babylon's own world of guardians and demons, for example.
- **Ten champions who should turn up in a scene.** Name the match and write the line.
- For each champion, what its three stars mean as a story. Pass this to ChatGPT.

Do one people at a time.

### Job 7. The philosophers' questions: `philosophers.md`
Agora's philosophers give advice. One of Will's early ideas was for them to raise real questions, where the answers shape the run and none is marked right. Write three for each philosopher now in the Middle East matches: Al-Farabi, Al-Ghazali and Ibn Sina. Base each on something they really argued, with a source. The question is asked **after** them ("After Ibn Sina's floating man"), never **by** them.

An idea still to be tested: hints that come from these philosophers, so that a player learns what each one cares about by how they would play. Write five sample hints each. A hint is never wrong. It may be vague.

### Job 8. Check the history: `fact-check.md`
Go through CHAMPIONS.md and the "what is true" lines, one people at a time. For each claim give: right, wrong or not settled; the best source with a link; and better words if it is wrong. Museums, universities and translated texts come first. Say when a page could not be opened.

Look hardest at Jordan, Lebanon and Syria, where CHAMPIONS.md says the evidence is loosest or comes from another time or place.

---

## 4. Rules for the writing

- **Three sentences on screen at most.** Anything longer goes behind a tap. A line in play is 14 words or fewer.
- **Plain Australian English.** If a line needs reading twice, rewrite it.
- **If a line would teach, cut it until it only mentions.**
- **No prophecy, no chosen one, no ancient evil.** The sea is not wicked. It is the sea.
- **No grand empty words:** destiny, legend, realm, epic, eternal. The Tablet of Destinies is the exception, because that is its name.
- **Nobody explains buttons.** The Under-Scribe tells the story and never teaches the game.
- **Nothing depends on winning.** A player who loses gets a scene as good as one who wins.
- **Nothing depends on all three games.** Many people play two. Mark any line that only makes sense with three.
- **It must bear repeating.** Players will see a line many times. The dry ones last and the loud ones don't.
- **Names of places** are spelled as in STORY.md: Dhi Qar, Maysan, Babil, Diyarbakır.
- **Say it is invented when it is,** in the notes and never in the middle of play.

**Care**
- The section "Care" in the main guide is firm. Read it again before writing about Saudi Arabia, Yemen or Israel.
- The flood of Marib is told in the Qur'an, so that scene is told straight.
- Palmyra was badly damaged in 2015 and its old keeper was murdered. That is never near a joke.
- The Judeans were taken to Babylon by force. Nor is that.
- In "Job 6", Lamashtu is only a creature of dread. Nothing about children.

## 5. How to test your own work

Read only the lines a player would see, in order, and nothing else. Then answer:

1. Can you say who is telling this, and what he wants?
2. Would you know Hob from any other soldier?
3. Does each match start because of the one before?
4. Is there one line you would repeat to a friend?
5. Does the last scene need the first one?
6. Can you take out a third of it? Then do.

Finish with the handover note from the guide.
