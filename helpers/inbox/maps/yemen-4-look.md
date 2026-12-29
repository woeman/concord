# Yemen · Before the valley mist lifts

**Step 4 · Art proposal.** [Approved painting](https://github.com/woeman/concord/blob/7965301824a543d187e0c35b976edda6f46166b2/helpers/inbox/maps/yemen-1-look.png) · [Board plan](../../maps/yemen-layout.jpg) · [Frame study](./yemen-4-frame.png)

The eye should travel from the two pale outlets to two separate pools of green, then find the warm wall of Marib. Reserve the strongest green for irrigated ground. The blade of dry sand between the two gardens matters as much as the green.

## Ground assignments

Use the first colour in hollows and the second on raised faces, broken into broad patches along the contour. Relief is a proposed 0–1 setting. Tree counts are per land, including trees on the landmark. They are visual targets for the ground painter. Specific model notes take priority. Never add a second stand of trees to meet a number.

| Ground | Shadow | Sun | Trees | Relief | Exact board names |
| --- | --- | --- | --- | ---: | --- |
| Terraces | `#456038` | `#647D42` | 3 broad-leaved, 1 olive | 0.82 | Shaharah, Hajjah, Haraz, Dhamar, Zafar, Taizz |
| Red cliffs | `#713B32` | `#A55339` | 1 broad-leaved | 0.87 | Sirwah, The Great Dam, Bayda, Dathina, Habban, Wadi Doan |
| Dunes | `#C9955D` | `#EAC284` | None | 0.18 | Qarnaw, Sheba Sands, Shabwa, Northern Sands |
| Oasis | `#315C2D` | `#739A43` | 4 palms, 3 broad-leaved | 0.08 | Abyan Garden, Yasran Garden, Marib, Shibam |
| Coastal plain | `#BE9866` | `#D9BC8D` | 2 palms | 0.06 | North Tihama, Tihama, Zabid, Muza |
| Plateau | `#8A5A40` | `#BA885C` | 1 olive, 1 broad-leaved | 0.42 | Saada, Yathill, Sanaa, Rada, Timna |
| Volcanic coast | `#34333A` | `#63504C` | None | 0.64 | Aden, Qana |

### Edges and exceptions

- **The Great Dam** sits on red rock. Flatten the stream bed and keep both canal mouths clear. Use the warm coastal sand for the downstream wadi. Carry each water line into its own garden, with the outside bank of the north garden meeting Marib’s wall.
- **Abyan Garden and Yasran Garden** each get the four palms and three lower orchard crowns from the garden sheet. Turn the northern fork towards Marib and fan the southern one out towards the dry ground. In Marib, restrict the green to the wall facing the gardens. Fade the far court into plateau dust. In Shibam use only the four palms and a narrow green floor.
- **Western ridge** gets shade on the west face and warm edges on its east-facing steps. In Shaharah retain one open strip across the gorge. In Haraz place the stepped hill behind the seat. For Sanaa, Saada and Taizz place any extra mountain mass behind the buildings.
- **South and east** retain rust shoulders behind the coastal shelf. In Wadi Doan, place the cliff on the far side and let the orchard ribbon follow the foot. In Aden and Qana use pale dust on the walking surfaces. Let the bay show through the shore mesh.
- **Silhouettes** take priority over scatter. Keep the inner 30% of each land’s short axis as quiet ground around the number position. Reserve a second clear strip for the nameplate. Place large landmarks just off this space. Where the [words file](https://github.com/woeman/concord/blob/206cd3afe39c0981085efd576de80ceedc741e18/helpers/inbox/maps/yemen-words.mjs) already triggers scenery, count it towards the allowance. Preserve its seven highland flags.
- **Sea and beyond.** Grade deep blue `#102F52` through `#19586B` to a narrow turquoise shallows line `#2B989E`. Expose rough layered rock on the seaward cut. Continue quiet honey sand at the northern and eastern inland edges. Keep the board outline and the neighbours in the [map guide](../../CHATGPT-MAPS.md) authoritative.

## Morning

From the default camera, south is nearest and east is right. Start with an east-south-east sun, azimuth 105° clockwise from north, altitude 19°. Warm direct light `#FFD89C` strikes the sluice lips and Shibam roof rims. A cool `#7892AF` fill should keep stone readable in the west. Let shadows travel left and slightly away from the viewer. Keep the dune crests dimmer than the limestone gates.

Use two feathered bands of `#B8CBD4` mist at 8–14% opacity between Haraz and Hajjah and below Shaharah. Keep the top two thirds of the steps sharp. No overhead haze on the dam, the north-eastern dunes or the writing. Make the mist still.

### Four small movements

| Place | Cue | Limit |
| --- | --- | --- |
| The Great Dam | One narrow glint slides down each fall, 0.3 s apart. | Share one 2.8 s texture cycle. No spray particles. |
| Marib | A fine smoke thread bends away from the gate. | One soft strip behind the houses, fading within one roof height over 8 s. |
| Qana | The boat lifts, settles and rolls very slightly against the quay. | One hull, 4.5 s period, roll under 2°, travel under 1% of hull length. |
| Wadi Doan | A pair of dark kites circles the high shelf. | One broad 20 s loop above the cliff, away from tiles. Omit their shadows first if costly. |

For reduced motion keep the fixed highlight, omit smoke and birds and settle the boat. Treat these as design targets. No animation is bundled.

## The frame

![Four proposed ornaments for Yemen](./yemen-4-frame.png)

**On record.** The [Smithsonian frieze S1986.509](https://www.si.edu/object/architectural-frieze%3Afsg_S1986.509) has a row of ten ibex heads. [The Marib nomination, fig. 37](https://whc.unesco.org/document/191751#page=25) records a local ibex-head frieze. [Walters 21.67](https://art.thewalters.org/object/21.67/) is a second-century AD South Arabian vine relief with grapes and leaves.

**Design idea.** One bronze finish, pale alabaster and a turquoise echo of the channels. Use the V between the horns as the repeating joint. Use geometry alone for the upright rhythm. No letters, invented script, scripture or devotional images.

| Part of the sheet | Proposed cut and use |
| --- | --- |
| Upper left · panel | Rebuild one 128 × 128 repeating square. Match opposite vine tips on the tile boundaries. Keep the pattern at 5% contrast on opaque petrol. Leave a flat area under text. |
| Upper middle · corner | One 96 × 96 L with a single turquoise inset and a long grape tendril. Mirror for the remaining corners. Leave the inner quadrant open. |
| Upper right · crest | Draw a 64 px roundel with flared horns in bronze over alabaster. At 24 px keep the paired horns and pointed chin. Omit grapes first. |
| Lower strip · border | Redraw one 48 × 36 repeat from the centre of one bronze chevron to the next. Join continuous upper and lower rails and keep the head upright. Use full repeats between the corners. |

| Finish | Proposed values |
| --- | --- |
| Bronze shadow / body / glint | `#58371F` / `#AC763D` / `#E0BA79` |
| Panel | `#102729` |
| Single accent | `#42B9B0` |
| Alabaster and primary text | `#F4E5C3` |

For the flat panel colours, the proposed text gives about **12.5∶1** contrast and the turquoise gives **6.5∶1**. Use bronze along the edges. Keep all text on solid petrol. The sheet is a drawing reference. Rebuild the repeat joins from the middle of the pattern before use.
