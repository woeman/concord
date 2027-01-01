# Moab (Jordan, encounter 7): the brief every builder reads

**Will's words:** "extremely high quality", "differing colour schemes and land visuals for each", "some of the 3D models have been historically sloppy - make sure this is not the case", "exceptionally high quality". Dignified, mythic, never cartoony or blocky.

**The idea:** one white road through many small kingdoms. The King's Highway runs the whole length of a high limestone tableland that is cut by gorges. Its hard crossing is the Arnon.

**The moment:** the last hour before sunset after spring rain. A low sun from the WEST-SOUTH-WEST. Chalk-pale limestone and wheat gold on top, violet-blue shade in the gorges, the Dead Sea pale turquoise with white salt edges, rose and madder sandstone in the south, black basalt in the north-east.

**Palette**
| Use | Colours |
|---|---|
| Limestone (most buildings) | light `#efe2c4`, mid `#d9c49a`, shade `#a98f68`, joints `#8a7352` |
| Wheat plateau | `#d9b45c`, `#b98f3e`; spring green `#8fa04e` |
| Hills of the north | olive `#7f8f4f`, oak `#55683a` |
| Gorge rock, in level beds | `#c79f6e`, `#a9764f`, `#e3cda0`, `#7c5a4a` |
| Southern sandstone | rose `#c9684f`, madder `#97402f`, pale band `#e8b48a`, violet band `#7d4653` |
| Basalt (Bostra, Umm el-Jimal, Azraq) | `#3b3a3c`, `#55524f`, lichen `#8a8468` |
| Desert | `#dcb987`, `#c69a63`, flint `#8b7560` |
| Water | deep `#1d5f78`, shallow `#74c0bd`, salt `#f6efe6` |
| Cloth and paint accents | madder red `#a8322a`, indigo `#2f4a7a`, saffron `#e0a030`, black goat hair `#2a2422` |
| Metal | copper `#b56a3a`, verdigris `#5f9a86`, bronze `#a8743a` |

**The 33 lands** (names fixed, letter for letter). Renamed from the draft to stop two pairs being mixed up: Bosra is now *Bostra*, Rabba is now *Areopolis*, Desert Forts is now *Mephaat*.
North: Bostra, Gadara, Arbela, Pella, Ajlun, Gerasa, Umm el-Jimal, Succoth, Rabbath Ammon.
Moab: Heshbon, Nebo, Madaba, Ataroth, Dhiban, Arnon Gorge, Mephaat (Umm ar-Rasas).
South of the Arnon: Areopolis, Karak, Lejjun, Zoar, Tannur.
Edom: Bozrah, Feynan, Shobak, Petra.
Red south: Maan, Humayma, Rum, Ezion-Geber.
Desert road: Kharana, Azraq, Bayir, Jafr.
Key lands: Arnon Gorge, Dhiban, Karak. The player is the Moabites, at Dhiban. Map id `jor`, folder `maps/jordan/`.

**Rules**
- Write only inside `maps/jordan/`. Never touch shared files. Do not commit or push: the lead does that. Put scratch work in `/tmp/jor/<your name>/`.
- No borders of today, no holy figures, no readable invented inscriptions, no mosque, church or living shrine as a prize. Places holy to somebody (Nebo) are shown as land and craft.
- No paid services. Everything is drawn or sculpted here.
- The machine has 4 cores shared by several builders. Run ONE heavy job at a time (a bake or a browser), and stop it when done. Never `pkill` by name: other builders use the same programs.

**Lessons from earlier maps**
- The game doesn't draw faces that point the wrong way, though Blender's preview does. Check with back faces hidden.
- Two flat faces on the same plane bake black. Nothing may lie flat on the ground at z = 0.
- The camera is south of the board, 45 to 55 degrees above it. Fronts face -y (south). A city must never hide behind its own front wall or hill: low in front, tall behind.
- A landmark is 40 to 110 pixels wide most of the time. Strong outline, one strong colour, doors and people about twice life size. No thin poles or nets.
- Bases are uneven patches of ground that fall to nothing at the edge, never square tiles. No model stands on a visible plinth of bare dirt: the map's own ground is right beside it.
