// The camera views the arrow keys step through on the maps, besides the whole land, your own land and from above.
//   [name, places kept in the picture, side it is seen from in degrees (0 is south, 90 east), tilt from straight down, how close]
// link/camera.js works out the distance for the window. Names of places must match the map's own.
if (window.CONCORD) window.CONCORD.VIEWS = {
  irq: [
    ['The northern mountains', ['Duhok', 'Erbil', 'Sulaymaniyah', 'Halabja'], -28, 58],
    ['Baghdad and the two rivers', ['Baghdad', 'Babil', 'Karbala', 'Wasit', 'Diyala'], 18, 56],
    ['The southern marshes', ['Dhi Qar', 'Maysan'], -24, 58],
  ],
  tig: [
    ['The upper Tigris', ['Diyarbakır', 'Batman', 'Siirt', 'Mardin', 'Şırnak'], -20, 58],
    ['Lake Van', ['Van', 'Bitlis', 'Muş', 'Ağrı'], 30, 56],
    ['The Euphrates country', ['Şanlıurfa', 'Gaziantep', 'Adıyaman', 'Malatya'], 24, 57],
    ['The high plateau', ['Erzurum', 'Kars', 'Ardahan', 'Iğdır'], -24, 58],
  ],
  sau: [
    ['Hegra and the north-west', ['AlUla', 'Tabuk', 'Al Wajh', 'Tayma'], -22, 58],
    ['Down the Red Sea coast', ['Yanbu', 'Jeddah', 'Taif', 'Al Qunfudhah', 'Al Bahah'], 34, 57],
    ['Riyadh and the heartland', ['Riyadh', 'Al Kharj', 'Buraydah', 'Al Dawadimi'], 16, 56],
    ['The Empty Quarter', ['Rub al Khali', 'Sharurah', 'Najran'], -26, 58],
  ],
  irn: [
    ['Susa and the south-west', ['Khuzestan', 'Ilam', 'Lorestan', 'Chaharmahal and Bakhtiari'], -26, 58],
    ['The Caspian shore', ['Gilan', 'Mazandaran', 'Golestan', 'Tehran', 'Alborz'], 22, 57],
    ['The old Persian heartland', ['Fars', 'Isfahan', 'Yazd'], 24, 57],
    ['The eastern deserts', ['Kerman', 'Sistan and Baluchestan', 'South Khorasan'], -26, 57],
  ],
  bab: [
    ['Babylon', ['Babylon', 'Borsippa', 'Kish'], -22, 58],
    ['The Tigris shore', ['Ctesiphon', 'Seleucia', 'Suwaira', 'Dayr al-Aqul'], 24, 57],
    ['The old cities', ['Nippur', 'Isin', 'Abu Salabikh', 'Diwaniyah'], -24, 57],
  ],
  ahw: [
    ['Ur', ['Ur', 'Nasiriyah', 'Suq al-Shuyukh'], -24, 58],
    ['The great marshes', ['Central Marshes', 'Hawizeh Marsh', 'Chibayish'], 22, 57],
    ['Where the rivers meet', ['Al-Qurnah', 'Al-Madina', 'Majnoon', 'Al-Dair'], -20, 58],
    ['The way to the Gulf', ['Basra', 'Abu al-Khasib', 'Umm Qasr', 'Al-Faw'], 24, 57],
  ],
  jor: [
    ['Dhiban and the Arnon', ['Dhiban', 'Arnon Gorge', 'Ataroth', 'Madaba'], -24, 57],
    ['The green north', ['Gadara', 'Pella', 'Ajlun', 'Gerasa', 'Arbela'], 22, 57],
    ['Karak and the salt sea', ['Karak', 'Zoar', 'Areopolis', 'Lejjun'], -26, 57],
    ['Petra and the red south', ['Petra', 'Shobak', 'Humayma', 'Rum'], 24, 57],
  ],
  syr: [
    ['Palmyra and its spring', ['Palmyra', 'Heliaramia', 'Nazala'], -20, 57],
    ['The Orontes and the sea', ['Laodicea', 'Apamea', 'Epiphania', 'Antarados', 'Emesa'], 26, 57],
    ['The Euphrates', ['Zenobia', 'Circesium', 'Dura-Europos', 'Mari'], -24, 57],
    ['The black south', ['Damascus', 'Bostra', 'Trachonitis', 'Danaba'], 22, 57],
  ],
  isr: [
    ['Megiddo and the wide valley', ['Megiddo', 'Jezreel', 'Carmel', 'Gilboa', 'Beth Shean'], -22, 57],
    ['The Galilee', ['Upper Galilee', 'Hazor', 'Lower Galilee', 'Plain of Acco'], 24, 57],
    ['The hills and the salt sea', ['Judah', 'Jericho', 'Judean Desert', 'En Gedi'], -26, 57],
    ['The south', ['Beersheba', 'Arad', 'Negev', 'Zin', 'Besor'], 22, 57],
  ],
  far: { bab: 1.12 }, // how much further back than the whole land the camera may go, where the board has an edge that must not show
};
