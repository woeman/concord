# ChatGPT: the look of the champions

Read [AI-GUIDE.md](https://raw.githubusercontent.com/woeman/concord/main/AI-GUIDE.md) first. Its rules apply to everything here.

**Your job:** close the gap between each champion's painting and the 3D figure in the game, then paint the story pictures the game is missing.

---

## 1. The problem to solve

The paintings are superb. The figures built from them are good, and some lose what made the painting great: the face goes soft, fur turns to plastic, fire turns to cartoon flame, and a mane turns to leaves.

A figure is seen in two ways:

- **On the board,** small and from above, roughly 100 to 300 pixels tall. **The player sees their own champions from behind,** and only the rivals from the front. What survives is the outline, two or three main colours and the brightest spot. A champion whose whole character is in its face disappears on its own side.
- **Up close,** on its card and when the player zooms in. Here the face and the surfaces matter.

So every champion needs a strong back, seen from above, as well as a face. A good refinement works in both views. See a real match, with the player's own side nearest: [in-a-match.jpg](https://raw.githubusercontent.com/woeman/concord/main/helpers/compare/in-a-match.jpg).

## 2. What is fixed and what is open

**The painting decides the design.** On 28 December Will said that champions already painted are not to be repainted. On 29 December he said ChatGPT's art style could refine the champions further. So:

- **Normal work: refine.** Keep the same creature, the same idea at each star and the same colours. Improve how it reads, its face, its surfaces and its finish.
- **A new painting that replaces the old one: only when Will names that champion and asks for it.** Then section 6 applies.

If you think a painting itself is the weak point, say so in one line and carry on refining.

## 3. The style

Look at these before you draw anything. They set the standard:

- From Agora, paintings Will already approved: [Ifrit](https://raw.githubusercontent.com/woeman/Agora/main/bestiary/art/paintings/ifrit-3.jpg), [Algol, the Ghoul](https://raw.githubusercontent.com/woeman/Agora/main/bestiary/art/paintings/ghoul-3.jpg), [Manticore](https://raw.githubusercontent.com/woeman/Agora/main/bestiary/art/paintings/manticore-3.jpg), [Karkadann](https://raw.githubusercontent.com/woeman/Agora/main/bestiary/art/paintings/karkadann-3.jpg)
- From the new champions: [the Bull of Heaven](https://raw.githubusercontent.com/woeman/concord/main/helpers/paintings/gugalanna.jpg), [Illuyanka](https://raw.githubusercontent.com/woeman/concord/main/helpers/paintings/illuyanka.jpg), [the Grinning Mask](https://raw.githubusercontent.com/woeman/concord/main/helpers/paintings/grinmask.jpg)

**In words**
- Realistic dark fantasy oil painting. Real anatomy under everything, even stone.
- One strong warm light from the side, deep shadow, and a faint cool edge.
- Rich surfaces that say what they are made of: wet hide, cracked clay, worn gold, polished basalt.
- Thick, weighty shapes. Big heads, hands, paws and horns. A few large locks, scales and folds, never many thin ones.
- Faces with intent: grief, cunning, hunger, patience. Never blank, cute or smiling by accident.
- **Three stars, three outlines.** Filled in with black, the three stars should still be easy to tell apart. Changing only the colour is not enough.

**Avoid:** cartoon faces, round toy eyes, plastic shine, neon glow, spikes added for no reason, thin fussy detail, armour that could belong to anyone, and anything that looks like another champion on the list.

**A star tells a story.** Will's favourite example is Algol. At one star he wears a mask of a smiling face. At three stars he is so strong that he takes it off. Look for the version of that in each creature.

## 4. Working on one champion

Do one champion at a time, in this order. Free plans limit pictures and uploads, so think first and draw once.

**Step 1. Look.** Ask Will to upload that champion's picture from `helpers/compare/`. It shows the painting on top and the game figure below, so one upload is enough. Don't rely on opening a picture from a link. If you can't see it, say so.

**Step 2. Say what is wrong,** in no more than eight lines and before drawing:
- What the painting has that the figure has lost.
- What the board view needs, from the front and from behind: outline, main colours, brightest spot.
- What each star should add.
- The single change that would help most.

**Step 3. Draw the target sheet.** This is the main thing you make. One wide picture, 16:9, showing the three stars side by side **as finished game figures**: the painting's design, with the thickness and clear shapes of the best TFT figures. Seen from the front and a little above, as the game camera sees them. Plain dark charcoal-brown background, no scenery, no text.

**Step 4. Draw the turnaround,** once Will likes the target. One wide picture of the three-star form from the front, the side and the back, standing in a relaxed pose, all at the same height, with a fourth view **from behind and above, as its owner sees it on the board**. Even light, no dramatic shadow, nothing cut off. The builder needs this most, because nearly all the paintings show only the front.

**Step 5. Draw the face sheet,** for any champion whose face is on the list below. The head from the front, from three quarters and from the side, plus the same head with its mouth open in a roar or cry.

**Step 6. Write the builder's note,** using this form:

```
CHAMPION: name and id
KEEP: what is already right in the figure
OUTLINE: what must show in black at one, two and three stars
FROM BEHIND: what its owner sees from above, and what makes it exciting
SHAPES: what gets bigger, thicker, longer or simpler, with rough proportions
FACE: skull, brow, eyes, mouth, and what it is feeling
SURFACES: each material, its colour as a hex code, how rough or shiny it is
GLOW: what gives off light, its colour, and at which star
MOVEMENT: how it stands, and one habit that shows its character
SPELL: what the player should see at the moment it lands
```

**Optional: surface swatches.** Square 1024 by 1024 close-ups of one material, such as wet rat fur or cracked black basalt. Flat even light, no shadows, no edges and no object, so that the picture can repeat like a tile.

### File names

Save as PNG, or JPG at high quality:

| Picture | Name |
|---|---|
| Target sheet | `<id>-target.png` |
| Turnaround | `<id>-turnaround.png` |
| Face sheet | `<id>-face.png` |
| Swatch | `<id>-surface-<material>.png` |
| Builder's note | `<id>-notes.md` |

The ids are in [CHAMPIONS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHAMPIONS.md), beside each name. If you change something after Will replies, add `-v2`.

## 5. Which champions first

The figures with the widest gap come first. The order is Claude's view from the pictures. Will may change it, and so may you with a reason.

| | Champion | id | The main thing to win back |
|---|---|---|---|
| 1 | The Lion of Al-Lat | `allatlion` | A heavy, grieving stone lion. The mane at three stars is sun rays, not leaves |
| 2 | The Dog of Tyre | `tyredog` | A long, noble hunting hound with a glossy coat, not a cartoon boxer |
| 3 | The Worm of Haftvad | `haftvad` | One long fat living curve and a real face, not a skull on rings |
| 4 | The Face over the Door | `tombface` | A calm carved face you can see from across the board |
| 5 | Hannahanna's Bee | `bee` | At one star, clearly a bee and never a spider |
| 6 | Sheri and Hurri | `sherihurri` | Storm light from inside dark hide, not cartoon fire |
| 7 | The Scorpion Bird-man | `scorpionbird` | Broken black basalt held apart by light, not giraffe markings |
| 8 | The Eagle of Baalshamin | `eagle` | A fierce head, carved feathers, and night-sky wings that open |
| 9 | The Goat in the Thicket | `ramthicket` | The goat first and the tree second |
| 10 | The Sea-horse of Byblos | `seahorse` | A war horse from the sea, not a pony |

**Next ten:** `litan`, `asag`, `damrat`, `og`, `phoenix`, `fountaincat`, `ibex`, `reem`, `ghassul`, `twins`.

**Already strong, so leave until last:** `illuyanka`, `shamir`, `timnasnake`, `grinmask`, `ziz`.

Every new champion has a "What to fix" line in [CHAMPIONS.md](https://raw.githubusercontent.com/woeman/concord/main/helpers/CHAMPIONS.md).

**After the first five,** put all their target sheets side by side. Check that they look like one family, that no two share an outline, and that one coin still looks humbler than five. Fix the style before going on.

**Agora's own twenty** have approved paintings too, linked in the same list. Refine those only if Will asks.

## 6. A new painting, only when Will asks for it by name

> Create one wide landscape picture, 16:9.
>
> Use the uploaded pictures only as a guide to painting style: the brushwork, the realistic anatomy, the dark warm mood and the lighting. Don't copy their creatures.
>
> Subject: [name, and the first lines about it from CHAMPIONS.md].
>
> Paint this same character three times in one line-up, side by side, as three stages of growing power. All three are complete, evenly spaced and not touching. They stand on the same ground line, seen from the front and turned slightly to one side. Each is clearly bigger than the one before, and the third has a very different outline. Give them strong, weighty shapes that are easy to read from far away.
>
> LEFT, smallest: [one star]. CENTRE, larger: [two stars]. RIGHT, largest: [three stars].
>
> Style: realistic dark fantasy oil painting, rich detail in skin, fur, stone and metal, one strong warm light from the side. Plain dark charcoal-brown backdrop with no scenery. Leave a margin so nothing is cut off. No text, letters, numbers, borders, frames or pedestals.

Save it as `<id>-painting.png`.

## 7. The story pictures

These make the story something you can see, and most have only a stand-in today. Start here if Will would rather work on the story than the champions.

| File | Size | What |
|---|---|---|
| `under-scribe.png` | 1024 x 1536 | **Do this first.** The man who tells the whole story. Thin, in a wet hat, holding a clay tablet and a lamp, his face mostly in shadow. Tired, exact and kind. Not a wizard and not comic |
| `lost-company.png` | 2400 x 1350 | Twenty English archers of the 1290s in fog, with water where the road was. Plain wool and hoods, unstrung bows. No plate armour |
| `hob.png` | 1024 x 1536 | Hob Attwell, their captain. A hedger from Herefordshire, weathered, watchful, frightened of losing a man. *An idea, not on the wanted list* |
| `madam.png` | 1536 x 1024 | The white gyrfalcon the archers followed. Proud and unbothered. *An idea, not on the wanted list* |
| `blue-chip.png` | 1024 x 1024 | A chip of blue glazed brick on a cord, against rough wool |
| `opening.png` | 2560 x 1440 | The first cities at night, seen from the water: a stepped temple, reed houses, one lamp in a window, the tide already in the street |
| `ending-dry.png`, `ending-water.png` | 2560 x 1440 | The same view at sunrise, once with the water gone and once with it still there |

The falcon's moving frames, the maps' pictures and everything else are in [ART-WANTED.md](https://raw.githubusercontent.com/woeman/concord/main/ART-WANTED.md), with sizes. If you can't make the exact size, make the right shape as large as you can and say what size it is.

**Keep people the same.** Once Will likes the Under-Scribe, upload that picture again each time he appears. Do the same for Hob.

## 8. Other ways to help

- **Look over screens.** Ask Will for a screenshot. Name the three things that hurt it most, in order, and draw a corrected version. Check it against [the interface brief](https://raw.githubusercontent.com/woeman/concord/main/docs/UI-BRIEF.md) and [the look](https://raw.githubusercontent.com/woeman/concord/main/docs/LOOK.md). Text is at least 16 pixels, and nothing covers what is already there.
- **Spells.** One picture of the moment a spell lands. The player should know whose spell it is without reading.
- **The three-star moment.** What the player sees when a champion reaches three stars. Three pictures: before, during, after.

## 9. If you are Codex, or can run code and Blender

Will must ask for this by name first. Then:

- Read the [builder's guide](https://raw.githubusercontent.com/woeman/concord/claude/project-thread-gvif1e/origins/forge/maker/GUIDE.md) in full. The Blender scripts are on that branch, `claude/project-thread-gvif1e`. **Never merge that branch.** It also holds creatures Will has not approved.
- The limits for each figure are hard: 70,000, 85,000 and 100,000 faces at one, two and three stars; 18, 20 and 24 MB of pictures in memory; 3.5 MB a file; no more than 95 bones. All 14 movements must exist.
- Aim for about 5.5 MB a champion with everything in it. The whole site must stay under 600 MB.
- Check your own work beside the painting from the front and both front corners, then on the board. Passing the counts does not mean it looks right.
- Hand it over on your own branch. It goes live only after a test and a lag check, which Claude or Will does.

## 10. Before you hand over

- Is it the same creature as the painting?
- Can you tell the three stars apart in solid black?
- Would you know it at 100 pixels tall, from behind?
- Does the face mean something?
- Does each surface look like what it is made of?
- Could it be mistaken for another champion?
- Is there any text, border or cut-off edge?

Then finish with the handover note from the guide.
