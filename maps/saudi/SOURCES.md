# Saudi Arabia map: where it comes from

## Boundaries
- **Province borders and coast:** Natural Earth 1:10m, admin 1 and admin 0, from github.com/nvkelso/natural-earth-vector at commit `ca96624a56bd078437bca8184e78163e5039ad19`. Public domain. No credit is required. A line such as "Made with Natural Earth" is good manners.
- **The 13 provinces:** checked against Saudipedia (saudipedia.com) and Wikipedia ("Provinces of Saudi Arabia"). Both give the same 13.
- **Lines inside a province are ours.** No open-licence file of the governorates could be reached, so each province is split by nearness to real governorate seats. They are not official borders.
- **Corrections to Natural Earth:** Haql and the Gulf of Aqaba coast go to Tabuk. Al Birk and its coast go to Asir. Makkah's thin coastal strip beside Al Bahah is widened so that it stays whole at this scale. 20 towns are then checked to fall in the right province each time the map is built.

| Province | Territories and what they pay |
|---|---|
| Tabuk | Tabuk (wheat and fruit), Al Wajh (fishing), Tayma (dates) |
| Al Jawf | Sakaka (olives), Al Qurayyat (salt) |
| Northern Borders | Arar (phosphate), Rafha (livestock) |
| Hail | Hail (wheat) |
| Qassim | Buraydah (date trade) |
| Madinah | AlUla (tourism), Yanbu (oil refining), Al Mahd (gold mining) |
| Makkah | Jeddah (port trade), Taif (attar and pomegranates), Al Qunfudhah (fish and grain) |
| Al Bahah | Al Bahah (honey) |
| Asir | Abha (mountain tourism), Bisha (dates) |
| Jazan | Jazan (coffee) |
| Najran | Najran (copper), Sharurah (livestock) |
| Riyadh | Riyadh (finance), Al Kharj (dairy), Al Dawadimi (silver and granite), Wadi ad-Dawasir (wheat) |
| Eastern Province | Dammam (oil), Jubail (petrochemicals and steel), Al Ahsa (dates), Hafar al-Batin (sheep), Rub al Khali (Shaybah oil) |

## History, read at the source
| Used for | Source |
|---|---|
| Hegra: 111 tombs, 94 decorated, 1st century BC to 1st century AD | UNESCO World Heritage 1293 |
| Qaryat al-Faw, capital of Kinda | UNESCO, listed 2024 |
| The walled ruin at Thaj as one candidate for Gerrha | Wikipedia "Thaj", Saudipedia |
| Aelius Gallus, Najran, thirst and sickness | Wikipedia "Aelius Gallus" |
| 65 halts for the incense, and what it cost | Pliny, Natural History 12 (attalus.org) |
| Tabua sent home by Esarhaddon | Wikipedia "Tabua" |
| Mavia's raids and the peace on her terms | worldhistory.org |
| "King of the Arabs", "the gates of Najran", AD 328 | Namara inscription |
| Old and new gold at Mahd adh Dhahab | Saudipedia |
| The eruption of 1256 | US Geological Survey, Professional Paper 1862 |
| The great well at Tayma | Arab News 401188 |
| Coffee through Jeddah; Gulf pearling | Cambridge abstract; Qatar Digital Library |
| Bisha's caravan road and dates | discoveraseer.com |

## Not certain
- **What each place is known for** was checked only against search results and general knowledge, not a trade table. The weakest are Najran (copper), Al Dawadimi (silver and granite) and Rafha and Sharurah (livestock).
- **Gerrha has never been found.** Many scholars prefer Al Ahsa to Thaj. The house blurb says "may be".
- **The 1256 fire** was near Madinah. The card sets it "near Al Mahd", the territory that holds that lava field. "For weeks" is the usual account; the paper read did not confirm the length.
- **Hatim al-Tai and Antarah** are partly legend. The text says "in the stories" for Hatim.
- **The wheel count and age of the Tayma well** come from one newspaper.
- **Najran** was held by different people at different times. "Najranites" is our name for the house.

## Pictures and models
No paid tool and no credits were used for anything here.
- **Board models, `models/*.glb`:** shaped and painted by our own scripts in `build/models/`, run in Blender 5.3 on an ordinary processor. The shapes follow real places, such as Qasr al-Farid and Elephant Rock near AlUla, the Haddaj well at Tayma, the coral houses of old Jeddah, Rijal Almaa's stone towers, Najran's mud towers and Gulf dhows. They are simplified, not surveys. No one else's model was copied.
- **Two camels are free models from Meshy's community page.** Both are CC0, which asks for no credit. We give it anyway:

| File | Made by | Page |
|---|---|---|
| `sau-camel.glb` | Drift Lab 60 | https://www.meshy.ai/posts/01a1f9f1-b31a-7507-9aee-9827f07387b8 |
| `sau-camel2.glb` | luka.artist75 | https://www.meshy.ai/posts/01a217c4-223d-73c7-a955-c76b7a11832c |

- **A free goat** by aromo1606 (CC0, https://www.meshy.ai/posts/01a0917a-ad83-71c8-8ed1-aaf5a111a739) stands in some of the house scenes. The goats on the board are ours.
- **House scenes, `art/house-*.webp`, and leader pictures, `art/who-*.webp`:** rendered from the same models by `build/models/scenes.py` and `leaders.py`. No faces are invented: each leader is shown by a few objects from the written record. Nabonidus did leave carved reliefs of himself; his picture borrows only their moon, sun and star. The marks on stones, pages and the map are made up and say nothing.
- The other pictures in `art/`, and `ui/w-statue.webp`, are drawn by code in `build/art/`.
- The other files in `ui/` are Vassalia's own Iraq frames, recoloured by `build/frames.py`.
- A few small board pieces and the music are Vassalia's, loaded from Vassalia, not copied. Its domed shrine, spiral minaret, windmill and barn are left out.
