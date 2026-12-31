// Sheba • palette and drawing for the Yemen board. All lines on this board are design ideas.
// The approved briefs and historical references are linked in NOTES.md.
(() => {
  const ID = 'yem';
  if (typeof EASY_RULES !== 'undefined') { EASY_RULES.ROUNDS[ID] = 9; EASY_RULES.HEAD[ID] = 1; }
  if (typeof ALTN !== 'undefined') ALTN[ID] = 'Name today';
  const palettes = {
    terrace: ['#456038','#647D42',{broad:.75,olive:.25},.18,.82,'Shaharah|Hajjah|Haraz|Dhamar|Zafar|Taizz'],
    cliff: ['#713B32','#A55339',{broad:1},.046,.87,'Sirwah|The Great Dam|Bayda|Dathina|Habban|Wadi Doan'],
    sand: ['#C9955D','#EAC284',{palm:1},0,.18,'Qarnaw|Sheba Sands|Shabwa|Northern Sands'],
    oasis: ['#315C2D','#739A43',{palm:4/7,broad:3/7},0,.08,'Abyan Garden|Yasran Garden|Marib|Shibam'],
    coast: ['#BE9866','#D9BC8D',{palm:1},.09,.06,'North Tihama|Tihama|Zabid|Muza'],
    plateau: ['#8A5A40','#BA885C',{olive:.5,broad:.5},.095,.42,'Saada|Yathill|Sanaa|Rada|Timna'],
    lava: ['#34333A','#63504C',{broad:1},0,.64,'Aden|Qana']
  };
  const lands = {};
  for (const [k,[a,b,trees,dens,hills,places]] of Object.entries(palettes)) {
    if(typeof BIOMES!=='undefined') BIOMES[ID+k]={a,b,trees,dens,hills};
    places.split('|').forEach(p=>lands[p]=ID+k);
  }
  // Reserve the river bed for the dam and its two cuttings.
  if (typeof BIOMES !== 'undefined') BIOMES.yemchannel={...BIOMES.yemcliff,dens:0,hills:0};
  lands['The Great Dam']='yemchannel';
  if (typeof PROV_LAND !== 'undefined') PROV_LAND[ID]=lands;
  if (typeof THEMES !== 'undefined') THEMES[ID]={
    biome:{ TIH:'yemcoast',NOR:'yemterrace',SOU:'yemplateau',OAS:'yemoasis',CLF:'yemcliff',SAN:'yemsand',INC:'yemlava' },
    build:'yemstone',landmark:'ziggurat',accent:'#42B9B0',accent2:'#E0BA79',sea:['#102F52','#19586B','#2B989E']
  };
  if (typeof BUILD !== 'undefined') BUILD.yemstone={wall:'#cf9863',roof:'#ead6ac',roof2:'#b78955',tower:'#c68255',top:'crenel',stone:'#b58c67',flat:1,walls:['#a85f3f','#d39967','#bf804b']};

  // Local registrations allow the standalone page to use Concord's lighting without changing a live table on disk.
  if (typeof MAPLIGHT !== 'undefined' && MAPLIGHT) MAPLIGHT.LOOKS[ID]={
    sun:[.913,.326,.245],sunCol:'#FFD89C',sunK:3.95,sky:['#7892AF','#f3d7b6','#75563d'],skyK:1.04,
    haze:['#b8cbd4','#ffd89c',.135],mist:['#b8cbd4',0],shade:[.94,.99,1.14],glow:[1.04,1.0,.94],
    water:['#102f52','#19586b','#2b989e'],foam:.36,shine:['#134568','#e4cfad',.29],
    land:[[.84,.9,.88],[1.06,1.01,.93],.46,.65],sat:1,bank:['#b3734e','#492d27'],leaf:'#dbc470',
    wind:['#ecd5ab','#d39c57','#a75835'],trees:['palm','broad','olive']
  };
  if (typeof MAPALIVE!=='undefined' && MAPALIVE) MAPALIVE.DAY[ID]={
    sun:[.83,.51,.22],sunCol:'#ffe4ba',sunK:3.35,haze:['#b8cbd4','#ffdfa4',.12],mist:['#b8cbd4',0],
    shade:[.96,1,1.09],glow:[1.03,1,.97],hor:'#f3d7b6',dim:1
  };
  // ---------- the frames, tiles and buttons (ui/, made by ../iran/build/ui.mjs) and the colours of the panels ----------
  if (typeof document !== 'undefined' && document.currentScript && document.head) {
    const at = new URL('ui/', document.currentScript.src).href, u = (k, f) => `--${k}:url("${at}${f}.webp")`, tag = document.createElement('style');
    tag.textContent = `html[data-campaign=${ID}]{` + [
      ...Object.entries({ 'u-frame': 'frame', 'u-panel': 'panel', 'u-band': 'band', 'u-bandv': 'bandv', 'u-rl': 'rule-l', 'u-rr': 'rule-r', 'u-medal': 'medal', 'u-ring': 'ring', 'u-cloth': 'cloth', 'u-canopy': 'canopy', 'u-crest': 'crest', 'u-apron': 'apron',
        'u-pt': 'pillar-top', 'u-pm': 'pillar-mid', 'u-pf': 'pillar-foot', 'u-lamp': 'pendant', 'u-swag': 'swag', 'u-fringe': 'fringe', 'u-plaque': 'plaque', 'w-top': 'w-top', 'w-ledge': 'w-ledge', 'w-wall': 'w-wall', 'w-spl': 'w-spl', 'w-spr': 'w-spr',
        'w-tab': 'w-tab', 'w-tabon': 'w-tab-on', 'w-end': 'w-end', 'w-tile': 'w-tile', 'u-gold': 'w-btn', 'u-rim': 'w-rim' }).map(e => u(...e)),
      '--en:#206363;--en2:#123839;--disp:"Cinzel","Times New Roman",serif;--ts:1',
      '--c0:#091B1D;--c1:#102729;--c2:#163639;--c2b:#193C3F;--c3:#20484B;--c4:#31595A;--c5:#427272;--k0:9,27,29;--k1:16,39,41',
      '--kg:224,186,121;--gold:#E0BA79;--gold2:#F4E5C3;--gold-d:#AC763D;--acc:#42B9B0;--mut:#B9C2B7;--parch:#F4E5C3',
    ].join(';') + '}' + `html[data-campaign=${ID}] :is(.drawer,.box,.advise,.events){background-color:#102729}`;
    document.head.append(tag);
  }

  // Original ibex and vine drawings for Sheba. The references are linked in yemen-4-look.md.
  if (typeof MOTIFS !== 'undefined') {
    const P = motifPath, C = motifCircle, F = motifFill;
    const group = (x, y, s, body) => `<g transform="translate(${x} ${y}) scale(${s})">${body}</g>`;
    const mirror = body => body + `<g transform="scale(-1 1)">${body}</g>`;
    const ibex = (x, y, s, small) => group(x, y, s,
      mirror(F('M.65-4C2-15 11-17 16-4Q9-13 4-3Z M4-1Q5-4 10-4Q8-1 4-1Z')) +
      (small ? F('M-4-3Q0-5 4-3L2 5L0 10L-2 5Z') :
        P('M-3.8-3Q0-5 3.8-3L2 6L0 10L-2 6Z M-2 4L0 5L2 4', .82) +
        mirror(F('M1-.1Q2-2 3-1Q2 .7 1-.1Z'))));
    const grape = (x, y, s) => group(x, y, s,
      P('M0-1C-5-7-12 1-7 3C-5 4-4 2-5 1M0-1C5-7 12 1 7 3C5 4 4 2 5 1M0-1V-6Q-1-10-4-8', .9) +
      [[-2,1],[2,1],[0,4.4]].map(([a,b]) => C(a,b,1.55,1,true)).join(''));
    MOTIFS[ID] = {
      band: [20, motifRules(20) + ibex(10, 7.6, .43, true) + P('M0 5L4.5 10.5M15.5 10.5L20 5M0 8L2 10.5M18 10.5L20 8', 1.06)],
      corner: P('M3 60V3H60 M8 60C1 43 20 45 11 30S26 5 33 12S45 4 60 8 M4 10L10 4L16 10L10 16Z', 1.5) + grape(24,24,.94) + F('M12 37Q4 37 9 45Q14 43 12 37 M37 12Q37 4 45 9Q43 14 37 12'),
      pattern: [48, P('M0 0L48 48M48 0L0 48M0 24L24 0L48 24L24 48Z', .7) + grape(12,12,.81) + grape(36,36,.81) + grape(36,12,.81) + grape(12,36,.81)],
      emblem: C(32,32,29,.9,false,1.15) + ibex(32,29,1.44,false) + group(32,32,1,mirror(P('M2 19C7 18 7 9 14 9C19 9 20 13 19 15',1.3))) + grape(19,46,.49) + grape(45,46,.49) + F('M28 52L32 48L36 52L32 56Z'),
    };
    if (typeof SKY !== 'undefined') {
      // Western steps, two sluices against a low ridge and the white-crowned town.
      const buildings = [[0,11],[6,20],[12,17],[18,25],[24,22],[30,14],[36,21],[42,13]].map(([x,h]) =>
        `M${165+x} 48v-${h}h5v${h}zM${164.6+x} ${46-h}h5.8v1h-5.8Z`).join('');
      SKY[ID] = F('M0 34L23 19L32 21L51 8L75 25L106 37L139 29L167 13L182 16L190 20L212 32L240 18V48H0Z',.24) +
        F('M0 31H22V26H35V20H48V16H60V25H73V30H81V34H90V48H0ZM87 48V29H100V37H134V29H147V48H142V34H139V48H95V34H92V48Z',.78) +
        F(buildings+'M150 43H224V48H150Z',.7);
    }
  }

  // The emblems are visual ideas. The colours and the names come directly from the approved houses.
  if (typeof HERALD !== 'undefined' && HERALD.NATION && HERALD.H) {
    const gold = 'url(#hgGold)', edge = '#281D18';
    HERALD.NATION[ID] = {
      shape: 'round', band: 'hpTurq', bandCol: '#102729', metal: gold, charge: '#F4E5C3',
      crown: () => `<g stroke="${edge}" stroke-width="1" fill="${gold}"><path d="M34 24C31 10 23 7 15 16C23 0 37 4 45 19L50 10L55 19C63 4 77 0 85 16C77 7 69 10 66 24Z"/><path d="M43 22L50 13L57 22L50 29Z" fill="#42B9B0"/></g>`,
      sides: () => [1,-1].map(q => `<g transform="translate(50 54) scale(${q} 1)" stroke="${edge}" stroke-width=".7" fill="${gold}"><path d="M19 40Q47 19 42-8Q52 17 19 40ZM45 5Q36-4 44-16Q50-6 45 5ZM39 19Q39 7 49 5Q49 16 39 19ZM29 30Q36 20 46 23Q42 32 29 30Z"/><circle cx="39" cy="14" r="2.9"/></g>`).join(''),
      jewels: [[50,98.5,'hgTurq'],[21.5,74,'hgTurq'],[78.5,74,'hgTurq']],
    };
    Object.assign(HERALD.H, {
      Sheba: ['#603805','orle','lozenge'], Minaeans: ['#411B6E','chief','roundel'], Himyarites: ['#6B0B28','quarterly',''],
      Hadramis: ['#034653','pily',''], 'Muza shipowners': ['#112F70','wavy',''], Sulayhids: ['#76270B','chevron',''],
      Qasimids: ['#681948','bend','roundel'], Wahidis: ['#174625','fess','lozenge'],
    });
  }
  if (typeof EMBLEM !== 'undefined') Object.assign(EMBLEM, {
    Sheba: 'garden', Minaeans: 'camel', Himyarites: 'crown', Hadramis: 'gate', 'Muza shipowners': 'ship', Sulayhids: 'mountain', Qasimids: 'bridge', Wahidis: 'fortress',
    'Karib’il Watar': 'spear', 'Yasirum Yuhan’im': 'bow', 'Sa’dta’lab Yatlaf': 'shield', 'Sha’r Awtar': 'sword', 'Ilsharah Yahdub': 'pincer',
    'Shammar Yuhar’ish': 'horse', 'Yatha’amar Bayyin': 'wall', 'Lahay’at Awkan': 'chest', 'Madmun ibn Hasan': 'anchor', Ammisadaq: 'camel',
    'Al-Hamdani': 'ingot', 'Ma al-Sama': 'book', 'Al-Ashraf Umar': 'wheat', 'Yadaʿab Yagul': 'river', 'Shahar Hilal': 'scales',
    'Alhan Nahfan': 'dove', 'Shurahbil Yafur': 'garden', 'Al-Afdal al-Abbas': 'scroll',
  });

  // Original title vignette. Morning light catches the two outlets and the tops of the town walls.
  if (typeof mapArt === 'function') {
    const previousArt = mapArt;
    mapArt = (id, sx = '') => {
      if (id !== ID) return previousArt(id, sx);
      const uid = (id + sx).replace(/[^a-zA-Z0-9_-]/g, '');
      const palms = [[5,98,1.4],[23,94,1.1],[34,90,.76],[48,88,.71],[201,90,.9],[214,89,1.1],[229,95,1.6]].map(([x,y,k]) =>
        `<g transform="translate(${x} ${y}) scale(${k})"><path d="M-1 0Q1-9-1-18Q3-10 1 0Z M0-16Q-7-17-10-12Q-9-19-1-18Q-6-21-9-19Q-5-24 0-19Q1-23 7-24Q4-22 2-19Q9-23 11-17Q6-19 2-17Q8-17 9-12Q2-16 0-16" fill="#153E38"/></g>`).join('');
      const town = [13,17,24,20,14,18,10,19,14,10,8].map((h,i) =>
        `<g transform="translate(${128+i*6} ${60-h})"><path d="M0 0H7V${h}H0Z" fill="#9A6047"/><path d="M5 0H7V${h}H5Z" fill="#E8AE70"/><path d="M0 0H7M0 3H7" stroke="#FFE3A6"/><path d="M1 5v2M3 5v2" stroke="#573A3B"/></g>`).join('');
      const gates = [79,149].map(x =>
        `<g transform="translate(${x} 0)"><path d="M-4 75L-2 52H13L16 75Z" fill="#8C5135"/><path d="M0 75L1 51H16L18 75Z" fill="#F2CA86"/><path d="M5 75V58H12V75Z" fill="#4C3732"/><path d="M0 53H17M1 56H16" stroke="#FFEBB1" stroke-width="1.5"/><path d="M5 65L12 65L14 76H3Z" fill="#73C2BB"/><path d="M6 68L5 75M10 70L11 75" stroke="#DFFFF5"/></g>`).join('');
      return `<svg viewBox="0 0 240 100" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">
        <defs><linearGradient id="${uid}dawn" x2="0" y2="1"><stop stop-color="#5F8096"/><stop offset=".35" stop-color="#E7B581"/><stop offset=".62" stop-color="#FFDD94"/></linearGradient></defs>
        <rect width="240" height="100" fill="url(#${uid}dawn)"/><circle cx="192" cy="37" r="24" fill="#FFDDA0" opacity=".33"/><circle cx="192" cy="37" r="11" fill="#FFF2C4"/>
        <path d="M0 31L19 17L29 23L44 18L57 37L72 32L91 46L105 43L138 54L167 50L193 55L214 41L240 35V100H0" fill="#86717A"/>
        <path d="M0 52L26 32L42 39L60 29L71 47L91 53L109 56L148 54L240 45V100H0" fill="#B68065"/>
        ${town}<path d="M0 41L17 35L34 37L53 57L67 48L82 60H160L177 53L204 50L211 42L240 31V100H0" fill="#833D2B"/>
        <path d="M0 50L18 44L33 47L56 67L69 59L81 68L158 70L180 61L186 63L214 56L240 44V100H0" fill="#BA6240"/>
        <path d="M0 65L84 74H154L240 60V100H0Z" fill="#627436"/><path d="M70 75L83 61H153L177 75Z" fill="#BF8353"/><path d="M84 61H160" stroke="#F0C279" stroke-width="3"/>
        <path d="M98 75H144L181 100H53Z" fill="#D39B61"/><path d="M0 85L80 76L58 88L0 100ZM240 81L165 76L185 87L240 98" fill="#90A849"/>
        <path d="M88 72Q79 84 56 87T15 100H41Q48 95 69 91T92 73ZM155 72Q159 82 179 86T222 100H199Q192 95 171 91T151 73Z" fill="#45A19E"/>${gates}${palms}
      </svg>`;
    };
  }
  // Sized in cells. The fixed locations match the river courses, road, terraces and Qana coastline.
  // Other landmarks use Vassalia's own clear-of-town placement, with the required space booked first.
  const fixed = {
    'The Great Dam': [104.5,80.5,5.15,1.33],
    'Abyan Garden': [122.5,59.5,5.1,-.64],
    'Yasran Garden': [128.5,94.5,5.4,-2.13],
    Marib: [139.5,64.5,5.1,0],
    Qana: [225.4,131.6,5.85,.09],
    Shibam:[236.5,55.5,6.15,.05], Haraz:[48.5,84.5,4.33,-.19],
    Qarnaw:[95.5,16.5,3.5,.21]
  };
  // These pads in the relief are independent of the scenery density setting.
  const pads = {
    "The Great Dam": {"dam":[104.5,80.5,5.15,1.33]},
    "Abyan Garden": {"garden":[122.5,59.5,5.1,-0.64]},
    "Yasran Garden": {"garden":[128.5,94.5,5.4,-2.13],"awam":[115.5,107.5,3.1,0]},
    "Marib": {"marib":[139.5,64.5,5.1,0],"barran":[142.584,83.369,2.554,0]},
    "Sirwah": {"sirwah":[77.542,74.571,2.998,0],"mine":[91.607,63.404,2.283,0.215]},
    "Yathill": {"baraqish":[102.236,59.615,3.192,0]},
    "Qarnaw": {"caravan":[95.5,16.5,3.5,0.21],"town":[116.412,24.334,2.526,0.081]},
    "Saada": {"house2":[82.58,20.298,1.749,0.301]},
    "Shaharah": {"shaharah":[74.5,34.419,3.192,0.081],"terraces":[67.416,51.447,3.358,-0.06]},
    "Hajjah": {"terraces":[32.356,78.795,3.328,0.131]},
    "Sanaa": {"sanaa":[63.566,95.245,3.002,0.105]},
    "Haraz": {"terraces":[48.5,84.5,4.33,-0.19]},
    "North Tihama": {"tihama":[18.546,69.523,2.867,0.216]},
    "Tihama": {"tihama":[28.664,90.616,2.833,-0.008]},
    "Zabid": {"zabid":[40.227,138.755,2.875,0.046]},
    "Muza": {"market":[42.623,173.55,1.904,-0.272]},
    "Dhamar": {"mine":[77.267,121.543,2.269,-0.122],"farm":[71.542,118.415,2.406,-0.326]},
    "Zafar": {"castle2":[63.42,128.384,2.585,0.333]},
    "Taizz": {"market":[56.78,150.289,1.909,-0.305]},
    "Aden": {"aden":[66.174,183.174,3.358,0.785]},
    "Rada": {"town":[112.597,127.266,2.509,-0.198]},
    "Bayda": {"village":[133.258,147.703,2.47,0.308]},
    "Timna": {"timna":[137.615,103.642,3.164,-0.326]},
    "Dathina": {"house1":[166.705,137.53,2.082,-0.249]},
    "Sheba Sands": {"castle1":[147.752,31.365,2.767,0.296]},
    "Shabwa": {"shabwa":[173.205,75.216,3.568,0.271]},
    "Habban": {"village":[184.573,138.358,2.587,0.233]},
    "Qana": {"qana":[225.4,131.6,5.85,0.09],"incense":[217.361,114.491,2.777,0.251]},
    "Wadi Doan": {"doan":[231.448,85.753,3.784,-0.323],"incense":[207.415,80.32,2.925,0.348]},
    "Shibam": {"shibam":[236.5,55.5,6.15,0.05]},
    "Northern Sands": {"castle1":[161.701,30.259,3.824,0.018]}
  };
  // Raise a sheet of rock and cultivated land from the flat interior of each carved tile.
  // Each cell is divided into four squares. Empty squares are skipped, and the outside
  // edge ends just below the slab surface. The old bevel and the colour ribbon stay clear.
  const scenery = { field:null, plate:null, shelf:null };
  const loadArt = async (folder, name) => {
    const response=await fetch(new URL('../land/'+name,folder).href);
    if(!response.ok) throw new Error(name+' '+response.status);
    return response;
  };
  async function imageAt(folder,name){
    const blob=await (await loadArt(folder,name)).blob(), image=new Image();
    const uri=URL.createObjectURL(blob);
    try{ image.src=uri;await image.decode();return image; }
    finally{URL.revokeObjectURL(uri);}
  }
  async function landscape(folder) {
    try {
      const [plate,bytes]=await Promise.all([imageAt(folder,'ground.webp'),loadArt(folder,'relief.bin').then(r=>r.arrayBuffer())]);
      const board=MAPS[ID];
      if(bytes.byteLength!==(2*board.W+1)*(2*board.H+1))throw new Error('Mismatched relief');
      scenery.plate=plate;
      scenery.field=new Uint8Array(bytes);
    } catch(e){console.warn('Using the plain ground drawing', e);}
    try {
      const image=await imageAt(folder,'shelf.webp');
      scenery.shelf=new THREE.Texture(image);
    } catch(e){console.warn('Using the animated sea alone',e);}
  }
  function heightAt(i,x,z) {
    const a=scenery.field;
    if(!a||x<0||z<0||x>=MAPD.W||z>=MAPD.H)return 0;
    const stride=2*MAPD.W+1,u=Math.floor(x*2),w=Math.floor(z*2),j=w*stride+u;
    const h=q=>a[q]?a[q]/24:-.034;
    const p=2*x-u,r=2*z-w,l=h(j),b=h(j+1),c=h(j+stride),d=h(j+stride+1);
    return Math.max(0,p+r<1?l+(b-l)*p+(c-l)*r:d+(b-d)*(1-r)+(c-d)*(1-p));
  }
  function raiseGround(v){
    if(!scenery.field)return;
    const T=THREE,w=MAPD.W,h=MAPD.H,n=2*w+1,a=scenery.field;
    const cells=atob(MAPS[ID].g),quads=v.tiles.map(()=>[]);
    for(let k=0,pos=0;k<cells.length;k+=2){
      const id=cells.charCodeAt(k)-1,until=pos+cells.charCodeAt(k+1);
      if(quads[id])for(let t=pos;t<until;t++){
        const q=2*((t%w)+Math.floor(t/w)*n);
        for(let j of [q,q+1,q+n,q+n+1])
          if(a[j]||a[j+1]||a[j+n]||a[j+n+1])quads[id].push(j);
      }
      pos=until;
    }
    for(const [i,ls] of quads.entries()){
      if(!ls.length)continue;
      const t=v.tiles[i],old=t.mesh.geometry,cap=old.groups[0],sides=old.groups[1];
      if(!cap||!sides||old.index||old.userData.yemRelief)continue;
      const ids=new Map(),pts=[],uvs=[],extra=[],start=old.attributes.position.count;
      const vert=j=>{
        if(ids.has(j))return ids.get(j);
        const x=(j%n)*.5,z=Math.floor(j/n)*.5,y=a[j]?a[j]/24:-.034;
        const idx=start+pts.length/3; ids.set(j,idx);pts.push(x,t.top+y,z);uvs.push(x,-z);
        return idx;
      };
      for(const j of ls)extra.push(vert(j),vert(j+n),vert(j+1),vert(j+1),vert(j+n),vert(j+n+1));
      const geom=new T.BufferGeometry(),ix=[];
      const extend=(key,more,size)=>{
        const before=old.attributes[key].array,full=new Float32Array(before.length+more.length);
        full.set(before);full.set(more,before.length);
        geom.setAttribute(key,new T.BufferAttribute(full,size));
      };
      extend('position',pts,3);extend('uv',uvs,2);
      for(let k=0;k<cap.count;k++)ix.push(k+cap.start);
      for(const k of extra) ix.push(k);
      const end=ix.length;
      for(let k=0;k<sides.count;k++)ix.push(k+sides.start);
      geom.setIndex(ix);geom.addGroup(0,end,0);geom.addGroup(end,sides.count,1);
      geom.computeVertexNormals();
      // Keep Concord's rounded, bevelled sides on the original vertices.
      geom.attributes.normal.array.set(old.attributes.normal.array);
      geom.computeBoundingSphere();geom.userData.yemRelief=true;
      t.mesh.geometry=geom; old.dispose();
    }
  }

  // Scenery idea. Give each patch a gap of sky, a darker core and a broken,
  // sunlit rim. The crowns in the two landmark gardens stay on their own beds.
  function addGroves(v, MAPD, THREE, heightAt) {
    if (MAPD.id !== 'yem') return;
    // x, z, stand type, prevailing direction, scale. The lowest layer
    // fills the step from a baked landmark base into the painted fields.
    const sites = {
      'Abyan Garden': [[110.4,59.8,'fruit',-.39,.92],[126.5,52,'fruit',.28,1],
        [121.5,68.4,'fruit',-.94,1.04],[112,50,'hedge',-.33,.93],[106.9,65,'hedge',-.51,.78]],
      'Yasran Garden': [[125,85,'fruit',.29,.88],[109.7,98.7,'fruit',-1.04,.95],
        [122.7,104,'fruit',-.46,1.06],[135.2,95.1,'hedge',.66,.92],[110.8,108,'hedge',.27,.83]],
      Marib: [[131.8,68.9,'palm',-.58,.94],[145.8,69.7,'hedge',.08,.62]],
      'North Tihama': [[26,46,'palm',-.32,1.07],[23.5,71.6,'hedge',.37,.86]],
      Tihama: [[22.7,89,'palm',.34,.97],[31,109,'hedge',-.37,.92]],
      Zabid: [[34.1,132.8,'palm',-.71,1.03],[48.5,123.5,'hedge',.28,.78]],
      Muza: [[49.5,170,'palm',-.73,1.13],[39.4,147.5,'hedge',.38,.95]],
      Dhamar: [[65.6,117.2,'hedge',.13,.92]],
      'Wadi Doan': [[228.6,91,'fruit',-.18,.78],[239,90.9,'hedge',-.48,.82]],
      Shibam: [[211,59.8,'hedge',-.18,.89],[240.4,63.6,'hedge',-.3,.82]]
    };
    const tau = Math.PI * 2, { cos, sin, hypot } = Math;
    const soil = new Uint8Array(MAPD.W * MAPD.H), run = atob(MAPD.g);
    for (let n = 0, k = 0; k < run.length; k += 2) {
      const end = n + run.charCodeAt(k + 1);
      soil.fill(run.charCodeAt(k), n, end); n = end;
    }
    // Keep foliage out of the wadi, the two channels and the caravan line.
    const lanes = [
      [[104,80.5],[111,82.4],[129,79.5],[143.4,72.1]],
      [[107,78],[112,77],[116,73],[117,67],[121,62]],
      [[107,84.6],[112,85],[120,88],[125,92]],
      [[100,53.6],[118.3,55.45]], [[190,72],[211,62.8],[229,62.8],[251,57.3]],
      [[95,59.1],[118,85],[130.8,103.5],[168.4,86.9]],
      [[116.5,70],[112.4,66.7],[112,62.4],[116,55.9],[120,55]],
      [[122.2,60.5],[128,57],[130.3,59],[135,61.2]],
      [[124.8,61.2],[123,65],[124.8,71.3],[128.6,72.5]],
      [[120,88.4],[116,90.2],[112.5,94.1],[112,102.1],[116.5,102.2]],
      [[127.8,97],[125.8,99.4],[121,99.7],[119.8,103],[119.4,107.2]],
      [[127,94.7],[135.4,90.4],[137.7,91.2]]
    ];
    const margin = [3.1,1.1,1.1,1.35,1.62,1.08,.81,.81,.81,.81,.81,.81];
    const exclude = [];
    for (const [i, t] of v.tiles.entries()) {
      const p = MAPD.p[i];
      exclude.push([p.lx+.5, p.ly+.5, 5.6]);
      for (const o of t.mesh.children) if (o.userData.sight)
        exclude.push([o.position.x, o.position.z, o.scale.x * 1.08 + .24]);
      for (const o of t.inst || []) if (o.mesh && o.j < o.mesh.count) {
        const m = o.mesh.instanceMatrix.array, a = o.j * 16;
        const r = hypot(m[a],m[a+1],m[a+2]);
        exclude.push([m[a+12],m[a+14],r * (o.key.startsWith('tree-') ? .43 : 1.08)]);
      }
    }
    const palette = new Map();
    const tint = (c,k=1) => {
      if (!palette.has(c)) palette.set(c,new THREE.Color(c).convertSRGBToLinear());
      const t = palette.get(c);
      return [k*t.r, k*t.g, k*t.b];
    };
    const material = new THREE.MeshStandardMaterial({
      vertexColors:true, roughness:.95, metalness:0, side:THREE.DoubleSide
    });
    const planted = [];
    let budget = 24950;
    for (const [i,t] of v.tiles.entries()) {
      const sitesHere = sites[MAPD.p[i].n];
      if (!sitesHere || t.mesh.children.some(o=>o.userData.yemenGrove)) continue;
      const pos = [], rgb = [];
      const tri = (a,b,c) => {
        for (const v of [a,b,c]) { pos.push(v[0],v[1],v[2]); rgb.push(...v[3]); }
      };
      const stitch = (a,b) => {
        for (let j=0;j<a.length;j++) {
          const n = (j+1)%a.length;
          tri(a[j],b[j],b[n]); tri(b[n],a[n],a[j]);
        }
      };
      const at = (x,z) => t.top + heightAt(i,x,z);
      const clear = (x,z,r,h) => {
        for (let j=0;j<8;j++) {
          const a = tau*j/8, u = x + (r+.6)*cos(a), w = z + (r+.6)*sin(a);
          if (soil[Math.floor(w)*MAPD.W+Math.floor(u)] !== i+1) return false;
        }
        for (const [u,w,r0] of exclude) if (hypot(x-u,z-w)<r+r0) return false;
        for (const [u,w,r0] of planted) if (hypot(x-u,z-w)<.79*(r+r0)) return false;
        for (const [k,path] of lanes.entries()) for (let j=1;j<path.length;j++) {
          const [u,w]=path[j-1], dx=path[j][0]-u, dz=path[j][1]-w;
          const f=Math.max(0,Math.min(1,((x-u)*dx+(z-w)*dz)/(dx*dx+dz*dz)));
          if (hypot(x-u-f*dx,z-w-f*dz) < r+margin[k]) return false;
        }
        const height=at(x,z), foot=.29*r;
        for (const [dx,dz] of [[foot,0],[-foot,0],[0,foot],[0,-foot]])
          if (Math.abs(at(x+dx,z+dz)-height)>.14*h+.06) return false;
        return true;
      };
      for (const [j,[cx,cz,kind,heading,size]] of sitesHere.entries()) {
        let seed = (i+51)*17317+(j+19)*1571;
        const rand = () => ((seed = (Math.imul(1664525,seed)+1013904223)>>>0)/4294967296);
        // A curved trunk and the knuckles left by old frond bases.
        const stem = (x,y,z,h,a,isPalm) => {
          const n=isPalm?6:5, rings=isPalm?9:2, bend=h*(isPalm ? .14 : .052);
          let low, u,w;
          for(let k=0; k<=rings; k++) {
            const f=k/rings, lean=bend*f*(1.55-.55*f);
            u=x+cos(a)*lean; w=z+sin(a)*lean;
            const r=h*(isPalm ? .047 : .072)*(1-.39*f)*(k%2?1:.79), c=k%2?0x956231:0x5f4027;
            const hi=Array.from({length:n},(_,m)=>{
              const b=m*tau/n+a;
              return [u+r*cos(b),y+h*(k?f:-.18),w+r*sin(b),tint(c,.76+.42*rand())];
            });
            if(low)stitch(low,hi);
            low=hi;
          }
          const cap = [u,y+h,w,tint(0x58311d)];
          for(let k=0;k<n;k++)tri(low[(k+1)%n],low[k],cap);
          return [u,y+h,w];
        };
        // Small asymmetric crowns, with cooler undersides and a lit top.
        const tuft = (x,y,z,r,h,c,n=5) => {
          const a=rand()*tau, top=[x+.09*r,y+h,z,tint(c,1.64)],
            foot=[x,y-h,z,tint(c,.34)], lo=[],hi=[];
          for(let m=0;m<n;m++) {
            const b=m*tau/n+a, s=r*(.84+rand()*.31);
            lo.push([x+s*cos(b),y-h*(.12+.25*rand()),z+.87*s*sin(b),tint(c,.52+.29*rand())]);
            hi.push([x+.74*s*cos(b+.36),y+h*(.36+.35*rand()),z+.73*s*sin(b+.36),tint(c,.91+.43*rand())]);
          }
          stitch(lo,hi);
          for(let m=0;m<n;m++) {const k=(m+1)%n;tri(lo[m],lo[k],foot);tri(hi[k],hi[m],top);}
        };
        const palm = (x,y,z,h) => {
          const [u,b,w]=stem(x,y,z,h*.84,tau*rand(),true), start=rand()*tau;
          for(let m=0;m<15;m++) {
            const a=start+m*2.4+.16*rand(), tier=m%3;
            const length=(.5-.095*tier)*h*(.9+.21*rand()), curve=rand()*.14-.07;
            const colour=[0x345523,0x518030,0x88a83c][tier];
            const opt=t=> {
              const s=length*t, q=h*t*t*curve;
              return [u+cos(a)*s-sin(a)*q,b+length*(t*(.66+.49*tier)-1.09*t*t),w+sin(a)*s+cos(a)*q];
            };
            for(const dir of [-1,1]) {
              let prev=[u,b,w,tint(colour,.46)], edge;
              for(let m=1;m<=5;m++) {
                const f=m/5, [X,Y,Z]=opt(f), width=length*.174*sin(f*3.14159);
                const rib=[X,Y,Z,tint(tier===2?0xadc248:colour,1.12+f*.26)];
                const side=[X-sin(a)*dir*width+cos(a)*width*.46,Y-.8*width,
                  Z+cos(a)*dir*width+sin(a)*width*.46,tint(colour,.59+.33*rand())];
                const face=(A,B,C)=>dir>0?tri(A,C,B):tri(A,B,C);
                if(m>1)face(prev,rib,edge);
                if(m<5){
                  const notch=[X-sin(a)*dir*width*.65,Y-.58*width,Z+cos(a)*dir*width*.65,tint(colour,.68)];
                  face(m===1?prev:edge,rib,notch);
                  face(notch,rib,side);
                  edge=notch;
                }
                prev=rib;
              }
            }
          }
          for(let j=0;j<3;j++){
            const a=start+j*2.095;
            tuft(u+.063*h*cos(a),b-h*.145,w+.063*h*sin(a),h*.038,h*.078,0xbf7327,4);
          }
        };
        const fruit = (x,y,z,h) => {
          const [u,b,w]=stem(x,y,z,h*.59,tau*rand(),false), a=rand()*tau, tips=[];
          for(let j=0;j<5;j++){
            const f=a+j*1.257, r=h*(.22+.098*rand());
            const cy=b+h*(.18*rand()-.055);
            tips.push([u+(.235*h+.77*r)*cos(f),cy+.32*r,w+(.225*h+.66*r)*sin(f)]);
            tuft(u+.235*h*cos(f),cy,w+.225*h*sin(f),r,.91*r,
              [0x3d6628,0x749234,0x507026,0x466728,0x618323][j]);
          }
          tuft(u,b+.21*h,w,h*.275,h*.209,0x739131);
          for(let k=0;k<4;k++) {
            tuft(...tips[k],.064*h,.073*h,0xd28a2d,3);
          }
        };
        const brush = (x,y,z,h) => {
          const a=tau*rand(), coast=kind==='palm' || MAPD.p[i].r==='TIH';
          for(let j=0;j<4;j++) {
            const f=a+j*1.57+.22*rand(),r=h*(.30+.22*rand());
            tuft(x+.37*h*cos(f),y+h*.265,z+h*.34*sin(f),r,r*(.65+.45*rand()),
              (coast?[0x5e712f,0x888535,0x374925]:[0x345921,0x50791d,0x89a336])[j%3]);
          }
          for(let j=0;j<9;j++) {
            const f=a+j*2.4, len=h*(.58+.24*rand()), side=h*.099;
            const point=(r,t,q,c)=>[x+cos(f)*r-sin(f)*q,y+t,z+sin(f)*r+cos(f)*q,tint(c)];
            const A=point(.09*h,0,0,0x33451b),B=point(.63*len,.77*len,side,0x829137),
              C=point(len,len,0,coast?0xb5a956:0x9bb43b),E=point(.49*len,.61*len,-side,0x526226);
            tri(A,B,C);tri(A,C,E);
          }
        };
        const place=(fn,a,b,s) => {
          const h=s*size, r=h*(fn===palm ? .5 : fn===fruit ? .54 : .86);
          for(let k=0;k<9;k++) {
            const angle=k*2.4, d=k*.152;
            const x=cx+size*(cos(heading)*a-sin(heading)*b+d*cos(angle)),
              z=cz+size*(sin(heading)*a+cos(heading)*b+d*sin(angle));
            if(!clear(x,z,r,h))continue;
            const prior=pos.length;
            fn(x,at(x,z),z,h);
            const cost=(pos.length-prior)/9;
            if(cost>budget) {pos.length=rgb.length=prior;return;}
            planted.push([x,z,r]);budget-=cost;return;
          }
        };
        if(kind==='palm') {
          place(palm,-1.19,.02,2.52);place(palm,1.07,-.35,2.03);
        } else if(kind==='fruit') {
          for(let k=0;k<4;k++) place(fruit,(k-1.5)*1.37,.28*rand()-.14,1.02+.38*rand());
        }
        for(let k=0;k<5;k++) {
          const a=(k-2)*.91+.68*(rand()-.5), b=(kind==='hedge' ? .28 : 1.03);
          const side=kind==='palm' && k%3===1?-1:1;
          place(brush,a,side*(b+rand()*.95-.24),.38+.49*rand());
        }
      }
      if(!pos.length) continue;
      const geometry=new THREE.BufferGeometry();
      geometry.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));
      geometry.setAttribute('color',new THREE.Float32BufferAttribute(rgb,3));
      geometry.computeVertexNormals();
      const mesh=new THREE.Mesh(geometry,material);
      mesh.castShadow=mesh.receiveShadow=true;
      mesh.userData.yemenGrove=true; mesh.raycast=()=>{};
      t.mesh.add(mesh);
    }
  }
  // Only the cliff faces towards open water receive talus. The base of each cut
  // stays fixed below the lifting tile, so the sea does not rise on selection.
  function exposedStone(v){
    const T=THREE,rle=atob(MAPS[ID].g),cell=[];
    for(let i=0;i<rle.length;i+=2)for(let j=0;j<rle.charCodeAt(i+1);j++)cell.push(rle.charCodeAt(i));
    const wet=(x,z)=>x>=0&&z>=0&&x<MAPD.W&&z<MAPD.H&&cell[(z|0)*MAPD.W+(x|0)]===0;
    let seed=249100;
    const rng=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
    const pos=[],tint=[];
    function lip(x,z,along,across,dx,dz,high,c){
      const n=5,base=[],mid=[],top=[];
      for(let k=0;k<n;k++){
        const a=(k+.25*rng())*Math.PI*2/n,off=along*Math.cos(a),out=across*Math.sin(a);
        const px=off*dx-out*dz,pz=off*dz+out*dx;
        const ring=(scale,y)=>[x+px*scale,y,z+pz*scale];
        base.push(ring(1.21,-.19));mid.push(ring(.83+.34*rng(),high*(.49+rng()*.34)));
        top.push(ring(.61+.33*rng(),high*(.84+.21*rng())));
      }
      const tri=(a,b,d,col)=>{
        const q=col*(.82+rng()*.3);
        for(const p of [a,b,d]){
          pos.push(...p);
          const v=q*(.46+.54*Math.min(1,p[1]));
          tint.push(c.r*v,c.g*v,c.b*v);
        }
      };
      for(let i=0;i<n;i++){
        const j=(i+1)%n;
        tri(base[i],mid[i],base[j],.76);tri(base[j],mid[i],mid[j],.69);
        tri(mid[i],top[i],mid[j],.95);tri(mid[j],top[i],top[j],1);
        tri(top[j],top[i],[x,high*1.07,z],1.15);
      }
    }
    for(const [i,t] of v.tiles.entries()){
      const g=t.mesh.geometry,p=g.attributes.position.array;
      const ramp=[12,13,14,15].includes(i),basalt=i===19||i===27;
      const c=new T.Color(ramp?'#ba895c':basalt?'#51413c':'#9e6343').convertSRGBToLinear();
      const group=g.groups[1]; if(!group)continue;
      for(let k=group.start;k<group.start+group.count;k+=3){
        const a=3*(g.index?g.index.array[k]:k),b=a+3;
        if(p[a+1]>-.55||p[b+1]>-.55||p[a+7]<1)continue;
        const ax=p[a],az=p[a+2],len=Math.hypot(p[b]-ax,p[b+2]-az);
        if(len<.01)continue;
        const dx=(p[b]-ax)/len,dz=(p[b+2]-az)/len;
        const count=Math.max(1,Math.round(len*1.65));
        for(let j=0;j<count;j++){
          const dist=(j+.3+rng()*.4)*len/count,x=ax+dx*dist,z=az+dz*dist;
          if(!wet(x-dz*.93,z+dx*.93)||rng()<(ramp?.46:.13))continue;
          if(Math.hypot(x-224.7,z-133.8)<3.12||Math.hypot(x-66.2,z-183.2)<2.5)continue;
          const d=.018+rng()*.27;
          // Short seams of angular cobbles wash down beyond the tide line.
          const shelf=.5+.5*Math.sin(x*.67+z*.26+.48*Math.sin(.96*z));
          if(shelf>.49 && rng()<.87){
            const n=ramp?1:3;
            for(let h=0;h<n;h++){
              const along=(rng()-.5)*1.2,step=.53+rng()*(.96+.61*shelf);
              const px=x-dz*step+along*dx,pz=z+dx*step+along*dz;
              if(!wet(px,pz)||Math.hypot(px-224.7,pz-133.8)<3.3||Math.hypot(px-66.2,pz-183.2)<2.6)continue;
              const r=.082+.19*rng()**2;
              lip(px,pz,1.24*r,r,dx,dz,r*(1.07+.85*rng()),c);
            }
          }
          lip(x-dz*d,z+dx*d,.42+rng()*.49,.24+rng()*.63,dx,dz,t.top*(.32+.61*rng()+.14*shelf),c);
          if(rng()<.41){
            const q=.52+.62*rng();
            lip(x-dz*q,z+dx*q,.18+rng()*.24,.18+rng()*.21,dx,dz,.15+.38*rng(),c);
          }
        }
      }
    }
    if(!pos.length)return;
    const g=new T.BufferGeometry();
    g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('color',new T.Float32BufferAttribute(tint,3));
    g.computeVertexNormals();
    const o=new T.Mesh(g,new T.MeshStandardMaterial({roughness:1,vertexColors:true}));
    o.userData.yemenGrove=true;o.userData.yemenBank=true;o.raycast=()=>{};o.castShadow=o.receiveShadow=true;
    v.tiles[0].mesh.parent.add(o);
  }

  // The paint and the raised banks sample one set of curves in board space.
  function waterlines(){
    const fit=(name,x,z)=>{
      const [a,b,k,t]=fixed[name];
      return [a+k*(x*Math.cos(t)+z*Math.sin(t)),b+k*(z*Math.cos(t)-x*Math.sin(t))];
    };
    const splines=[
      [fit('The Great Dam',.64,.55),fit('The Great Dam',.64,.97),[115.4,74],[117,67],
        fit('Abyan Garden',0,1.065),fit('Abyan Garden',0,.694)],
      [fit('The Great Dam',-.64,.55),fit('The Great Dam',-.64,.97),[115.6,86],[120,88],
        fit('Yasran Garden',0,1.04),fit('Yasran Garden',0,.694)]
    ];
    return splines.map(pts=>{
      let [x,z]=pts[0],samples=[];
      for(let j=1;j<pts.length;j++){
        const [u,v]=pts[j],last=j===pts.length-1;
        const X=last?u:(u+pts[j+1][0])*.5,Z=last?v:(v+pts[j+1][1])*.5;
        for(let i=0;i<34;i++){
          const t=i/34, a=(1-t)*(1-t), b=2*t*(1-t),d=t*t;
          samples.push([x*a+u*b+X*d,z*a+v*b+Z*d]);
        }
        x=X;z=Z;
      }
      samples.push([x,z]);return samples;
    });
  }
  // Land rises independently, so leave the cut lines open and attach every
  // stone to the land below it. The original painted stream crosses the seam.
  function cutBanks(i,soil,at,tri,shade,lump,fan){
    if(i>2)return;
    let seed=21273;
    const r=()=>((seed=(Math.imul(1103515245,seed)+12345)>>>0)/4294967296);
    const inside=(x,z,p=.29)=>{
      for(const dx of [-p,p])for(const dz of [-p,p])
        if(soil[Math.floor(z+dz)*MAPD.W+Math.floor(x+dx)]!==i+1)return false;
      return true;
    };
    const palette=[0xab7844,0xba9365,0x865838,0xf0c589,0xc49862,0xb5814f,0x916a48];
    for(const line of waterlines()){
      for(const sign of [-1,1]){
        let span=.72;
        for(let j=1;j<line.length-2;j++){
          const [x,z]=line[j],[u,v]=line[j+1],dx=u-x,dz=v-z,ds=Math.hypot(dx,dz);
          span+=ds;
          if(span<.245+.15*r()||ds<.003)continue;
          const a=Math.atan2(dz,dx), cx=Math.cos(a),cz=Math.sin(a);
          const offset=sign*(.672+.104*Math.sin(j*.153)+r()*.105);
          const ox=x-offset*cz,oz=z+offset*cx;
          if(inside(ox,oz,.53)&&j>=7&&j<line.length-24) {
            const h=.076+.126*r(),l=Math.min(.26,span*.461),w=.112+.078*r(),k=palette[Math.floor(r()*palette.length)];
            const y=at(ox,oz),top=[],base=[];
            for(const [a,b] of [[-l,-w],[l,-w],[l,w],[-l,w]]){
              const X=ox+cx*a-cz*b,Z=oz+cz*a+cx*b;
              base.push([X,y-.058,Z,shade(k,.42)]);
              top.push([X+(.5-r())*.062,y+h+r()*.046,Z+(.5-r())*.062,shade(k,1.03+.44*r())]);
            }
            for(let q=0;q<4;q++){
              const n=(q+1)%4;
              tri(base[q],top[q],top[n]);tri(top[n],base[n],base[q]);
            }
            tri(top[0],top[2],top[1]);tri(top[0],top[3],top[2]);
            const b=sign*(.29+.49*r()),rx=ox-b*cz,rz=oz+b*cx;
            if(inside(rx,rz,.66)&&r()<.78){
              const rise=at(rx,rz),w=.093+.24*r();
              if(r()<.42 || !i)lump(rx,rise,rz,w,w*.72,a,k);
              else if(r()<.41)fan(rx,rz,w*1.46,a,true);
              else lump(rx,rise+w*.29,rz,w,w*.94,a,r()>.5?0x4a7228:0x759336,true,5);
            }
          }
          span=0;
        }
      }
    }
  }

  // Scree and low plants share the local vegetation mesh and lift with it.
  function addScrub(v, MAPD, THREE, heightAt) {
    if(MAPD.id!=='yem')return;
    const {sin,cos,hypot,floor,PI}=Math, tau=PI*2, W=MAPD.W;
    const soil=new Uint8Array(W*MAPD.H), bytes=atob(MAPD.g), areas=v.tiles.map(()=>[]);
    for(let k=0,n=0;k<bytes.length;k+=2){
      const id=bytes.charCodeAt(k), end=n+bytes.charCodeAt(k+1);
      soil.fill(id,n,end); if(areas[id-1])for(let j=n;j<end;j++)areas[id-1].push(j);
      n=end;
    }
    // Preserve the channels, dry wash, caravan track, reservoir and two wadis.
    const paths=[
      [2.95,[80.63,105.35],[91.38,96.11],[99,85],[104.5,80.5],[111,82.4],[129,79.5],[143.4,72.1]],
      [2.06,[190,72],[211.4,62.8],[229.3,62.8],[251,57.3]],
      [1.87,[68.1,72.1],[82.4,57.3],[100.33,53.6],[118.25,55.45]],
      [1.17,[107,78],[112,77],[116,73],[117,67],[120.3,62.4]],
      [1.17,[107,84.6],[112,85],[120,88],[125.2,92.4]],
      [.49,[116.5,70],[112.4,66.7],[112,62.4],[116,55.9],[120,55]],
      [.49,[122.2,60.5],[128,57],[130.3,59],[135,61.2]],
      [.49,[124.8,61.2],[123,65],[124.8,71.3],[128.6,72.5]],
      [.49,[120,88.4],[116,90.2],[112.5,94.1],[112,102.1],[116.5,102.2]],
      [.49,[127.8,97],[125.8,99.4],[121,99.7],[119.8,103],[119.4,107.2]],
      [.49,[127,94.7],[135.4,90.4],[137.7,91.2]],
      [.76,[211.4,133],[182.75,109],[168.4,86.87],[130.8,103.5],[118.25,85],[95,59.15],[93.2,38.8],[68,16.6]]
    ];
    const banks = new Map();
    const bucket=(x,z)=>(floor(z/6)*64+floor(x/6));
    const mask=(bins,x,z,r)=>{
      const d=r+1.75;
      for(let b=floor((z-d)/6);b<=floor((z+d)/6);b++)
        for(let a=floor((x-d)/6);a<=floor((x+d)/6);a++){
          const id=b*64+a;
          if(!bins.has(id))bins.set(id,[]);
          bins.get(id).push(x,z,r);
        }
    };
    // Follow the same rounded corners as the brush strokes in the ground art.
    for(const [l,[r,...line]] of paths.entries()){
      let [a,b]=line[0];
      for(let k=1;k<line.length;k++){
        const [u,w]=line[k], [e,f]=line[k+1]||line[k], rounded=l>=3&&k+1<line.length;
        const X=rounded?(u+e)/2:u,Z=rounded?(w+f)/2:w;
        const steps=Math.ceil((hypot(a-u,b-w)+hypot(X-u,Z-w))/.44);
        for(let j=0;j<=steps;j++){
          const q=j/steps,p=1-q;
          mask(banks,p*p*a+q*(2*p*u+q*X),p*p*b+q*(2*p*w+q*Z),r+.09);
        }
        a=X;b=Z;
      }
    }
    mask(banks,101.1,80.6,4.32);mask(banks,98.6,84.5,2.6);mask(banks,96.2,87.1,2.01);
    const free=(list,x,z,r)=>{
      if(list)for(let j=0;j<list.length;j+=3)
        if((list[j]-x)**2+(list[j+1]-z)**2<(r+list[j+2])**2)return false;
      return true;
    };
    const limits=[1300,1150,1150,1320,1460,1150,640,1250,1820,1670,1540,1720,1380,1340,1310,1290,
      1790,1660,1660,810,1150,1200,1160,1140,510,630,1240,840,1700,1800,530];
    for(let j=0;j<limits.length;j++) limits[j]*=([1,2,3,8,9,11,16,17,18,28,29].includes(j)?1.86:1.24);
    const green=new Set([1,2,8,9,11,16,17,18]), red=new Set([0,4,21,23,26,28]);
    const stone=[[0x8e7150,0xb69671],[0x8b513d,0xbe7752],[0xb19062,0xe0c191],
      [0x564641,0x98786a],[0x665d49,0xa19a6f]];
    const pigment=new Map(), shade=(k,f)=>{
      if(!pigment.has(k))pigment.set(k,new THREE.Color(k).convertSRGBToLinear());
      const c=pigment.get(k);return [f*c.r,f*c.g,f*c.b];
    };
    const material=new THREE.MeshStandardMaterial({vertexColors:true,roughness:.97,side:THREE.DoubleSide});
    for(const [i,t] of v.tiles.entries()){
      const existing=t.mesh.children.find(o=>o.userData.yemenGrove);
      if(existing?.userData.scrub)continue;
      const P=[],C=[],p=MAPD.p[i], at=(x,z)=>t.top+heightAt(i,x,z), centres=[], blocked=new Map();
      const wet=green.has(i),coast=p.r==='TIH',sand=p.r==='SAN'||i===6,lava=i===19||i===27;
      const pair=stone[sand||coast?2:wet?4:lava?3:red.has(i)?1:0];
      let seed=7907*(i+2), crowns=wet||i===10||i===28||i===29?5:0;
      const R=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)/4294967296);
      const tri=(a,b,c)=>{for(const d of [a,b,c]){P.push(d[0],d[1],d[2]);C.push(...d[3]);}};
      const core=t.mesh.children.filter(o=>o.userData.sight);
      for(const o of core)mask(blocked,o.position.x,o.position.z,o.scale.x*.998);
      for(const o of t.inst||[])if(o.mesh&&o.j<o.mesh.count){
        const m=o.mesh.instanceMatrix.array,j=16*o.j;
        mask(blocked,m[j+12],m[j+14],hypot(m[j],m[j+1],m[j+2])*(o.key?.startsWith('tree-') ? .5 : 1));
      }
      // Read the existing crowns once at half-cell resolution.
      if(existing){
        const a=existing.geometry.attributes.position.array,set=new Set();
        for(let j=0;j<a.length;j+=3){
          const x=floor(a[j]*2),z=floor(a[j+2]*2),k=x+2*W*z;
          if(!set.has(k)){mask(blocked,x*.5+.25,z*.5+.25,.41);set.add(k);}
        }
      }
      const cells=areas[i],ax=p.lx+.5,az=p.ly+.5;
      const clear=(x,z,r)=>{
        if(hypot(x-ax,z-az)<5.8+r || (Math.abs(x-ax)<6.5+r&&Math.abs(z-az-3.4)<1.9+r))return false;
        const pad=1.74+r;
        for(let j=floor(z-pad);j<=z+pad;j++)for(let k=floor(x-pad);k<=x+pad;k++)
          if(soil[j*W+k]!==i+1)return false;
        const k=bucket(x,z);return free(blocked.get(k),x,z,r)&&free(banks.get(k),x,z,r);
      };
      // Jagged stone shoulder or a flattened, slightly lobed canopy.
      function lump(x,y,z,r,h,a,k,leaf=false,n=5){
        const stem=[x,y+h,z,shade(k,1.42)], heel=[x,y-h*.76,z,shade(k,.31)],lo=[],hi=[];
        for(let j=0;j<n;j++){
          const q=a+tau*j/n,d=r*(.72+.32*R()),u=x+cos(q)*d,w=z+sin(q)*d*.83;
          lo.push([u,leaf?y-.19*h:Math.min(at(u,w),y)-.12*r,w,shade(k,.43+.15*R())]);
          hi.push([x+d*cos(q+.18)*.76,y+h*(.48+.37*R()),z+d*sin(q+.18)*.55,shade(k,.79+.49*R())]);
        }
        for(let j=0;j<n;j++){
          const m=(j+1)%n;tri(lo[j],hi[j],hi[m]);tri(lo[j],hi[m],lo[m]);tri(hi[m],hi[j],stem);
          if(leaf)tri(lo[j],lo[m],heel);
        }
      }
      function tree(x,z,s,a){
        const y=at(x,z), u=x+.11*s*cos(a),w=z+.11*s*sin(a);
        const root=[],tip=[];
        for(let j=0;j<5;j++){
          const q=j*tau/5;
          root.push([x+.098*s*cos(q),y-.22*s,z+.098*s*sin(q),shade(0x523b23,.67)]);
          tip.push([u+.036*s*cos(q),y+.81*s,w+.036*s*sin(q),shade(0x85623d,1)]);
        }
        for(let j=0;j<5;j++){const m=(j+1)%5;tri(root[j],tip[j],tip[m]);tri(root[j],tip[m],root[m]);}
        for(let j=0;j<5;j++){
          const q=a+2.4*j,d=j===4?0:.32*s;
          lump(u+d*cos(q),y+(.73+j*.052)*s,w+d*sin(q),(.38+R()*.071)*s,.24*s,q,
            [0x3a5a24,0x587322,0x3f5c20,0x647e2c,0x748739][j],true);
        }
      }
      function fan(x,z,h,a,lush){
        const y=at(x,z), tip=lush?0x9cad35:0xc5b25e;
        for(let j=0;j<8;j++){
          const q=a+j*2.4,r=(.33+.69*R())*h,up=h*(.48+.51*R()),u=cos(q),w=sin(q);
          const point=(d,s,f,c,b)=>[x+u*d-w*s,y+f,z+w*d+u*s,shade(c,b)];
          const base=point(0,0,-h*.19,0x493c20,.51),rim=point(r,0,up,tip,.81+.37*R());
          tri(base,point(r*.43,h*.145,up*.77,lush?0x34601c:0x747637,.78),rim);
          tri(base,rim,point(r*.37,-.145*h,up*.47,lush?0x557e23:0x8d8b3d,.97));
        }
      }
      function patch(x,z,focal){
        const s=(focal?1.23:.98)*(.74+.59*R()), h=at(x,z)-t.top;
        if(!clear(x,z,s*.61)||(sand&&h>.57)||centres.some(([a,b])=>hypot(x-a,z-b)<2.46))return;
        const prior=P.length, leafy=wet||i===28||i===29&&z>46, grass=!sand&&!lava;
        const a=tau*R(), canopy=crowns>0 && (focal||R()<.27) && clear(x,z,s*.94)&&h<3.8;
        if(canopy)tree(x,z,s*(focal?1.39:1.19),a);
        const count=sand?6:leafy?9:6;
        for(let j=0;j<count;j++) {
          const q=a+2.4*j,d=(j*.43+.31*R())*s, u=x+d*cos(q),w=z+d*sin(q)*.74;
          const r=s*(.24+.41*R())*(1-.091*j);
          if(!clear(u,w,r)||canopy&&j===0)continue;
          const y=at(u,w),g=R(), shrub=grass&&(g<(leafy ? .47 : coast ? .17 : .1));
          if(shrub)lump(u,y+.28*r,w,r,r*(.56+.42*R()),q,leafy?0x58782c:0x777730,true,5);
          else if(grass&&g<(leafy ? .84 : coast ? .6 : .32))fan(u,w,r,q,leafy);
          else lump(u,y,w,r,r*(.49+.48*R()),q,pair[R()<.49?0:1],false,j<3?5:4);
        }
        if(P.length/9>limits[i]) {P.length=C.length=prior;return;}
        if(P.length>prior){centres.push([x,z]);if(canopy)crowns--;}
      }
      // Form small crescents around landmarks before seeding the surrounding slopes.
      if(i===0)for(const [x,z] of [[103,87],[99.4,74.4],[97.1,78.7],[104.8,74.3],[108,74.8]])patch(x,z,true);
      for(const o of core){
        const phase=R()*tau;
        for(let j=0;j<7 && P.length/9<limits[i]*.65;j++){
          const a=phase+j*2.4,r=o.scale.x+.86+R()*1.35;
          patch(o.position.x+r*cos(a),o.position.z+r*sin(a),true);
        }
      }
      for(let j=0;j<210&&P.length/9<limits[i]-45;j++){
        const k=cells[floor(R()*cells.length)];
        patch(k%W+R(),floor(k/W)+R(),false);
      }
      if(i<3)cutBanks(i,soil,at,tri,shade,lump,fan);
      if(!P.length)continue;
      const mesh=existing||new THREE.Mesh(new THREE.BufferGeometry(),material);
      const geometry=new THREE.BufferGeometry();
      for(const [key,values] of [['position',P],['color',C]]){
        const arr=mesh.geometry.attributes[key]?.array||[], next=new Float32Array(arr.length+values.length);
        next.set(arr);next.set(values,arr.length);
        geometry.setAttribute(key,new THREE.BufferAttribute(next,3));
      }
      geometry.computeVertexNormals();mesh.geometry.dispose();mesh.geometry=geometry;
      mesh.castShadow=mesh.receiveShadow=true;mesh.userData.yemenGrove=true;
      mesh.userData.scrub=true;mesh.raycast=()=>{};if(!existing)t.mesh.add(mesh);
    }
  }

  // Two stationary veils rise behind the planted shelves.
  function addMist(v){
    const T=THREE,cv=document.createElement('canvas');cv.width=384;cv.height=128;
    const c=cv.getContext('2d'),buf=c.createImageData(384,128);
    const rnd=(a,b)=>{const k=Math.sin(a*167.89+b*73.19)*7516.84;return k-Math.floor(k);};
    function noise(x,z){
      const u=Math.floor(x),w=Math.floor(z),a=x-u,b=z-w;
      return (1-a)*((1-b)*rnd(u,w)+b*rnd(u,w+1))+a*((1-b)*rnd(u+1,w)+b*rnd(u+1,w+1));
    }
    for(let j=0;j<128;j++)for(let i=0;i<384;i++){
      const x=i/384,z=j/128,f=noise(9*x,5*z)*.49+noise(26*x,11*z)*.33+noise(63*x,25*z)*.18;
      const k=(j*384+i)*4,y=(z-.49-.096*Math.sin(18*x)-.35*(f-.5))/.245;
      const u=Math.exp(-y*y)*Math.sin(Math.PI*x)**1.2;
      buf.data.set([184,203,212,255*u*Math.max(0,f*1.66-.22)],k);
    }
    c.putImageData(buf,0,0);
    const map=new T.CanvasTexture(cv);map.encoding=T.sRGBEncoding;
    for(const [x,z,y,k,r] of [[45,81,4.42,36,-.22],[54,52,4.62,38,.32]]){
      const mesh=new T.Mesh(new T.PlaneGeometry(k,12),new T.MeshBasicMaterial({map,transparent:true,opacity:.24,depthWrite:false}));
      mesh.rotation.order='YXZ';mesh.rotation.y=r;mesh.rotation.x=-1.12;mesh.position.set(x,y,z);
      mesh.userData.yemenMist=true;mesh.raycast=()=>{};mesh.renderOrder=3;
      v.tiles[0].mesh.parent.add(mesh);
    }
  }

  // Marib material trial: deepen planted emerald and water, retain the
  // original baked exact geography, contours, marks and raised geometry.
  // A single constant shader uniform permits matched native QA; no extra
  // texture lookup, draw, geometry, per-frame update or owner rule.
  const maribArt={value:1};
  const seenArt=new WeakSet();
  function dressMaterial(m,kind){
    if(!m||seenArt.has(m)||(kind!=='land'&&!m.map))return;
    const prior=m.onBeforeCompile,cacheKey=m.customProgramCacheKey;
    m.userData.maribArt=maribArt;
    m.onBeforeCompile=function(sh,r){
      prior.call(this,sh,r);
      const anchor='#include <map_fragment>';
      if(!sh.fragmentShader.includes(anchor))return;
      sh.uniforms.uMaribArt=maribArt;
      const color = kind==='land' ? `
        #ifdef USE_MAP
        {
          vec3 yc=diffuseColor.rgb;
          float yl=dot(yc,vec3(.2126,.7152,.0722));
          float green=smoothstep(.004,.058,yc.g-yc.r)*smoothstep(.015,.065,yc.g-yc.b);
          float water=smoothstep(.015,.08,yc.b-yc.r)*smoothstep(.01,.06,yc.g-yc.r);
          float red=smoothstep(.06,.20,yc.r-yc.g)*smoothstep(.04,.14,yc.g-yc.b);
          float high=smoothstep(.07,.32,yl);
          vec3 foliage=yc*mix(vec3(.68,1.04,.92),vec3(.84,1.19,1.14),high);
          vec3 stone=yc*mix(vec3(.93,.85,.92),vec3(1.06,1.015,.96),high);
          vec3 clear=yc*mix(vec3(.81,1.10,1.16),vec3(.88,1.09,1.07),high);
          vec3 dressed=mix(yc,foliage,green*.82);
          dressed=mix(dressed,stone,red*.56);
          dressed=mix(dressed,clear,water*.55);
          diffuseColor.rgb=mix(yc,dressed,uMaribArt);
        }
        #endif
      ` : `
        #ifdef USE_MAP
        {
          vec3 mc=diffuseColor.rgb;
          float ml=dot(mc,vec3(.2126,.7152,.0722));
          float ochre=smoothstep(.025,.10,mc.r-mc.b)*smoothstep(.01,.055,mc.r-mc.g);
          float amber=smoothstep(.075,.42,ml);
          vec3 glazed=mc*mix(vec3(.87,.86,.94),vec3(1.08,1.025,.95),amber);
          diffuseColor.rgb=mix(mc,glazed,ochre*uMaribArt*.72);
        }
        #endif
      `;
      sh.fragmentShader='uniform float uMaribArt;\n'+sh.fragmentShader.replace(anchor,anchor+color);
    };
    m.customProgramCacheKey=function(){return 'marib-art-'+kind+'-'+cacheKey.call(this);};
    m.needsUpdate=true;seenArt.add(m);
  }

  let refreshPlate = () => {};
  function completeLandscape(v){
    if(v.tiles!==window.__v3?.()?.tiles || MAPD.id!==ID)return;
    const tex=v.tiles[0]?.topM?.map || scenery.groundTexture;
    for(const tile of v.tiles) dressMaterial(tile.topM,'land');
    if(scenery.plate && tex?.image && tex.image!==scenery.drawn){
      refreshPlate(tex.image);
      tex.needsUpdate=true;
    }
    addGroves(v,MAPD,THREE,heightAt);
    exposedStone(v);
    addScrub(v,MAPD,THREE,heightAt);
    addMist(v);
  }
  // Trim the game's extra scenery once when this board is built. Keep the placement,
  // tint, tile ownership and lift indices together. Towns in play and counters use other lists.
  const prepared = new WeakSet();
  function clearSightlines() {
    if (typeof MAPD === 'undefined' || MAPD?.id !== ID) return;
    const v = window.__v3?.();
    if (!v?.tiles?.length || prepared.has(v.tiles)) return;
    prepared.add(v.tiles);
    const cuts = Object.values(pads).flatMap(p=>Object.values(p));
    raiseGround(v);
    const tiles=v.tiles;
    queueMicrotask(()=>{if(tiles===v.tiles) completeLandscape(v);});
    const groups = new Map(), pose = new THREE.Matrix4();
    for (let i = 0; i < v.tiles.length; i++) {
      const t = v.tiles[i], p = MAPD.p[i], terrain = lands[p.n].slice(ID.length), pin = fixed[p.n];
      // A border is a single sheet. Avoid drawing a second pass through its back.
      if(t.rbm && t.rb && !t.rb.geometry.index) {
        const g=t.rb.geometry,p=g.attributes.position.array,indices=[];
        for(let j=0;j<p.length;j+=9){
          const i=j/3, up=(p[j+5]-p[j+2])*(p[j+6]-p[j])-(p[j+3]-p[j])*(p[j+8]-p[j+2]);
          if(up>=0)indices.push(i,i+1,i+2);
          else indices.push(i,i+2,i+1);
        }
        g.setIndex(indices);
        t.rbm.side=THREE.FrontSide;
        t.rbm.needsUpdate=true;
      }
      if (!t.inst?.length) continue;
      // Only non-interactive scatter. The garden models supply their own orchard and palms.
      const left = { tree: ({terrace:4, cliff:1, plateau:2, coast:0})[terrain] || 0,
        peak:scenery.field ? 0 : p.h ? 10 : pin ? 3 : 6, home:pin ? 1 : terrain === 'sand' ? 2 : 5, hamlet:pin ? 0 : 1 };
      const survivors = new Set();
      const order = t.inst.slice().sort((a,b) => (a.z - b.z) - .45 * (a.k - b.k));
      for (const o of order) {
        const m = o.mesh, k = o.key;
        if (!m?.userData?.ps || !(k.startsWith('mt-') || k.startsWith('tree-') || k.startsWith('yem-m-'))) {
          survivors.add(o); continue;
        }
        if (!groups.has(m)) groups.set(m, []);
        const bucket = k.startsWith('tree-') ? 'tree' : k.startsWith('mt-') ? 'peak' :
          k.includes('-house') ? 'home' : k.endsWith('-village') ? 'hamlet' : '';
        if (bucket && left[bucket] <= 0) continue;
        m.getMatrixAt(o.j,pose);
        const x = pose.elements[12], z = pose.elements[14], r = pose.getMaxScaleOnAxis();
        if (cuts.some(([a,b,size]) => Math.hypot(x-a,z-b) < size * 1.1 + r + .3)) continue;
        if (i===2 && Math.abs(z-(.344*(x-112)+85)) < 1.3+r) continue;
        if (i===0 && Math.abs(z-(85-.92*(x-99)))<1.65+r) continue;
        if (i===29 && Math.abs(z-(62.85-.18*(x-224)))<1.1+r) continue;
        if(scenery.field && bucket!=='peak'){
          const h=heightAt(i,x,z);
          if(bucket!=='tree'&&[
            heightAt(i,x+r*.72,z),heightAt(i,x-r*.72,z),
            heightAt(i,x,z+r*.72),heightAt(i,x,z-r*.72)
          ].some(y=>Math.abs(h-y)>.14))continue;
          // The former stock hills sometimes lifted a hut. Seat each prop again.
          const y=t.top+h-(bucket==='tree'?.07:.01);
          pose.elements[13]=o.y=y;
          m.instanceMatrix.array.set(pose.elements,o.j*16);
          m.instanceMatrix.needsUpdate=true;
        }
        if (bucket) left[bucket]--;
        survivors.add(o); groups.get(m).push(o);
      }
      t.inst = t.inst.filter(o => survivors.has(o));
    }
    for (const [m,list] of groups) {
      if (list.length === m.count) continue;
      const {ps,footing} = m.userData;
      list.sort((a,b)=>a.j-b.j).forEach((o,n) => {
        const old = o.j;
        if (old === n) return;
        m.instanceMatrix.array.copyWithin(n*16,old*16,old*16+16);
        if (m.instanceColor) m.instanceColor.array.copyWithin(n*3,old*3,old*3+3);
        if (footing) footing[n] = footing[old];
        ps[n] = ps[old]; o.j = n;
      });
      m.count = ps.length = list.length;
      if (footing) footing.length = list.length;
      m.instanceMatrix.needsUpdate = true;
      if (m.instanceColor) m.instanceColor.needsUpdate = true;
    }
  }

  const TOWN = {castle:['castle1',1.45],'castle~2':['castle2',1.45],house:['house1',.88],'house~2':['house2',.76],
    town:['town',1.6],village:['village',1.5],farm:['farm',1.32],mine:['mine',1.4],stall:['market',.7]};
  const AT = {
    'The Great Dam':['dam'], 'Abyan Garden':['garden'], 'Yasran Garden':['garden','awam'], Marib:['marib','barran'],
    Sirwah:['sirwah','mine'], Yathill:['baraqish'], Qarnaw:['caravan','town'], Saada:['house2'], Shaharah:['shaharah','terraces'],
    Hajjah:['terraces'], Sanaa:['sanaa'], Haraz:['terraces'], 'North Tihama':['tihama'], Tihama:['tihama'], Zabid:['zabid'],
    Muza:['market'], Dhamar:['mine','farm'], Zafar:['castle2'], Taizz:['market'], Aden:['aden'], Rada:['town'],
    Bayda:['village'], Timna:['timna'], Dathina:['house1'], 'Sheba Sands':['castle1'], Shabwa:['shabwa'],
    Habban:['village'], Qana:['qana','incense'], 'Wadi Doan':['doan','incense'], Shibam:['shibam'], 'Northern Sands':['castle1']
  };
  const META = Object.fromEntries(Object.entries({
    dam:[1.23,.55],garden:[1.12,.84],marib:[1.25,1.15],terraces:[1.21,1.37],shibam:[1.24,1.46],
    barran:[.92,.77],awam:[.94,.42],sirwah:[1.09,.51],baraqish:[1.15,.6],shaharah:[1.15,1.16],sanaa:[1.1,1.2],
    qana:[1.28,.92,'coast'],shabwa:[1.22,1],timna:[1.14,.64],zabid:[1.05,.52],tihama:[1.04,.68],
    aden:[1.21,.68,'coast'],doan:[1.19,1.12],incense:[.92,.82],caravan:[1.07,.91],
    village:[.89,.75],house1:[.75,.9],house2:[.63,1.63],mine:[.83,.62],town:[.91,.75],market:[.69,.72],
    farm:[.88,.43],castle1:[.95,.84],castle2:[.94,1.12]
  }).map(([kind,[r,h,where]])=>['yem:'+kind,{r,h,where}]));
  if (typeof MODELS3D !== 'undefined' && MODELS3D.need && typeof SIGHTS !== 'undefined' && typeof document !== 'undefined' && document.currentScript) {
    const M = MODELS3D, at = new URL('models/', document.currentScript.src).href, KEY = f => `${ID}-m-${f}`, wide = {};
    const TYPE = { 5120: Int8Array, 5121: Uint8Array, 5122: Int16Array, 5123: Uint16Array, 5125: Uint32Array, 5126: Float32Array }, PARTS = { SCALAR: 1, VEC2: 2, VEC3: 3 };
    // the one kind of file build/models writes: a mesh of small whole numbers with its picture beside it
    const readModel = async buf => {
      const v = new DataView(buf), jl = v.getUint32(12, true), j = JSON.parse(new TextDecoder().decode(new Uint8Array(buf, 20, jl))), bin = 28 + jl, node = j.nodes.find(n => n.mesh !== undefined), pr = j.meshes[node.mesh].primitives[0], sc = node.scale || [1, 1, 1], mv = node.translation || [0, 0, 0];
      const read = i => { const a = j.accessors[i], b = j.bufferViews[a.bufferView], A = TYPE[a.componentType], n = PARTS[a.type], z = A.BYTES_PER_ELEMENT, w = (b.byteStride || n * z) / z, src = new A(buf.slice(bin + (b.byteOffset || 0) + (a.byteOffset || 0), bin + (b.byteOffset || 0) + (a.byteOffset || 0) + ((a.count - 1) * w + n) * z)), d = a.normalized ? { 1: A === Int8Array ? 127 : 255, 2: A === Int16Array ? 32767 : 65535 }[z] : 1, out = new Float32Array(a.count * n); for (let q = 0; q < a.count; q++) for (let c = 0; c < n; c++) out[q * n + c] = src[q * w + c] / d; return out; };
      const p = read(pr.attributes.POSITION), g = new THREE.BufferGeometry(), ix = j.accessors[pr.indices], ib = j.bufferViews[ix.bufferView], I = TYPE[ix.componentType], from = bin + (ib.byteOffset || 0) + (ix.byteOffset || 0); for (let i = 0; i < p.length; i++) p[i] = p[i] * sc[i % 3] + mv[i % 3];
      g.setAttribute('position', new THREE.BufferAttribute(p, 3)); g.setAttribute('normal', new THREE.BufferAttribute(read(pr.attributes.NORMAL), 3)); g.setAttribute('uv', new THREE.BufferAttribute(read(pr.attributes.TEXCOORD_0), 2)); g.setIndex(new THREE.BufferAttribute(new I(buf.slice(from, from + ix.count * I.BYTES_PER_ELEMENT)), 1)); g.computeBoundingBox(); g.computeBoundingSphere();
      const im = j.images[0], iv = j.bufferViews[im.bufferView], url = URL.createObjectURL(new Blob([buf.slice(bin + (iv.byteOffset || 0), bin + (iv.byteOffset || 0) + iv.byteLength)], { type: im.mimeType })), img = new Image(), t = new THREE.Texture(); img.src = url; await img.decode(); URL.revokeObjectURL(url);
      t.image = img; t.flipY = false; t.encoding = THREE.sRGBEncoding; t.anisotropy = 8; t.needsUpdate = true; return { g, t };
    };
    const load = f => fetch(`${at}${f}.glbz`).then(r => { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }).then(readModel).then(m => { const k = KEY(f), b = m.g.boundingBox; M.geo[k] = m.g; M.pic[k] = m.t; wide[k] = Math.max(b.max.x - b.min.x, b.max.z - b.min.z); }).catch(() => M.failed.push(KEY(f)));

    const own = { need: M.need, versions: M.versions, get: M.get }, pieces = {}; let asked = null;
    for (const k in TOWN) { const p = k.split('~')[0]; (pieces[p] || (pieces[p] = [])).push(KEY(TOWN[k][0])); wide[KEY(TOWN[k][0]) + '*'] = TOWN[k][1]; }
    M.versions = (id, piece) => id === ID ? pieces[piece] || [] : own.versions(id, piece);
    M.get = (key, s) => key.startsWith(ID + '-m-') ? M.done[ID] && M.geo[key] ? { g: M.geo[key], k: wide[key + '*'] * s / wide[key] } : null : own.get(key, s);
    M.need = id => {
      if (id !== ID) return own.need(id); if (!window.THREE) return Promise.resolve();
      return asked || (asked = Promise.all([...new Set(Object.values(AT).flat().concat('boat', Object.values(TOWN).map(t => t[0])))].map(load).concat(landscape(at))).then(() => { M.done[ID] = true; if (M.onReady) M.onReady(ID); }));
    };

    // Reuse a single clear patch on each sluice. All clocks are local to the scene.
    // The physical water is baked, so reduced motion still shows both outlets.
    const quiet = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)');
    const layer = (geo,col,a=1) => {
      const m=new THREE.Mesh(geo,new THREE.MeshBasicMaterial({color:col,transparent:true,opacity:a,depthWrite:false,side:THREE.DoubleSide}));
      m.raycast=()=>{}; return m;
    };
    function details(group,kind,put) {
      const tau=2*Math.PI, calm=quiet && quiet.matches;
      const animate=(o,fn)=>{ if(!calm) o.onBeforeRender=()=>fn(performance.now()*.001); };
      if(kind==='qana'){
        // The quay projects over the slab. Carry its stonework down to the sea.
        const hull=put(['boat',-.21,-.232,.47,.29,-.08]);
        if(hull)animate(hull,t=>{ hull.position.y=-.232+.004*Math.sin(t*tau/4.5); hull.rotation.z=.024*Math.sin(t*tau/4.5+.6); });
      }
      if(kind==='dam'){
        const plane=new THREE.PlaneGeometry(.129,.018);
        for(const q of [-1,1]){
          const glint=layer(plane,0xb9fff1,.6); glint.rotation.x=-1.06;
          const pose=t=>{ const f=((t+2.8-(q>0?.3:0))%2.8)/2.8;
            glint.position.set(q*.64,.217-.039*Math.floor(f*4),.166+.292*f);
            glint.material.opacity=.64*Math.sin(Math.PI*f);
          };
          pose(.86); animate(glint,pose); group.add(glint);
        }
      }
      if(kind==='marib'&&!calm){
        const strip=new THREE.PlaneGeometry(.14,.91,1,18), pos=strip.attributes.position;
        const smoke=new THREE.Mesh(strip,new THREE.ShaderMaterial({transparent:true,depthWrite:false,side:THREE.DoubleSide,
          vertexShader:'varying vec2 p; void main(){p=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',
          fragmentShader:'varying vec2 p; void main(){float a=1.-smoothstep(.02,.49,abs(p.x-.5));gl_FragColor=vec4(.92,.89,.79,.44*a*(1.-p.y));}'}));
        smoke.raycast=()=>{}; smoke.position.set(0,1.40,-.114); smoke.frustumCulled=false;
        animate(smoke,t=>{for(let i=0;i<pos.count;i++){
          const f=strip.attributes.uv.getY(i);
          pos.setX(i,((i%2)-.5)*(.036+f*.12)-f*.41+.039*Math.sin(f*8-t*tau/8));
        } pos.needsUpdate=true;});
        group.add(smoke);
      }
      if(kind==='doan'&&!calm){
        const wings=new THREE.BufferGeometry();
        wings.setAttribute('position',new THREE.Float32BufferAttribute([-.15,.045,-.02,-.05,0,.04,0,0,-.024,0,0,-.024,.05,0,.04,.15,.045,-.02,-.045,0,.01,.045,0,.01,0,0,-.078],3));
        for(const q of [0,1]){
          const kite=layer(wings,0x2a2230); kite.frustumCulled=false;
          animate(kite,t=>{const a=t*tau/20+q*1.25;
            kite.position.set(.68*Math.cos(a),1.37+.17*q+.061*Math.sin(2*a),-.31+.32*Math.sin(a));
            kite.rotation.set(.08,-a,.21*Math.cos(a));});
          group.add(kite);
        }
      }
    }
    // Suppress the second quarry and palm stand where the sculpt provides them.
    if (typeof prodFx==='function'){
      const original=prodFx;
      prodFx=pr=>{
        const a=original(pr);
        if(typeof MAPD!=='undefined' && MAPD && MAPD.id===ID){
          if(/stone|salt|brick/i.test(pr)) a.delete('quarry');
          if(/dates/i.test(pr)) a.delete('palm');
        }
        return a;
      };
    }
    const base={at:SIGHTS.at,meta:SIGHTS.meta,build:SIGHTS.build}, stuff={};
    SIGHTS.at=(map,name,biome)=>map===ID ? (AT[name]||[]).map(k=>'yem:'+k) : base.at(map,name,biome);
    SIGHTS.meta=key=>META[key]||base.meta(key);
    const masonry=new Set(['dam','marib','shibam','qana','terraces'].map(KEY));
    const material=k=>{
      if(stuff[k])return stuff[k];
      // Reuse the packed colour map for shallow joints on the five masonry
      // meshes. Keep the smaller decorative objects on the plain material.
      const photo=M.pic[k];
      const m=stuff[k]=new THREE.MeshStandardMaterial({
        map:photo, roughness:.84, metalness:0, color:new THREE.Color(1.1,1.08,1.06),
        envMapIntensity:1.25, bumpMap:masonry.has(k)?photo:null, bumpScale:.019
      });
      if(masonry.has(k))dressMaterial(m,'stone');
      return m;
    };
    SIGHTS.build=(key,api,x,y,z,s,ry,R,seed)=>{
      if(api.map!==ID||!META[key])return base.build(key,api,x,y,z,s,ry,R,seed);
      if(!M.done[ID])return;
      const kind=key.slice(4);
      queueMicrotask(clearSightlines);
      queueMicrotask(()=>{
        if(MAPD.id!==ID)return;
        const v=window.__v3&&window.__v3(),i=MAPD.p.findIndex(p=>p.n===api.name),tile=v&&v.tiles[i];
        if(!tile || !M.geo[KEY(kind)])return;
        const group=new THREE.Group(),seat=pads[api.name]?.[kind];
        let size=s*META[key].r*.97,angle=ry;
        if(seat) [x,z,size,angle]=seat;
        group.position.set(x,tile.top+.012+heightAt(i,x,z),z); group.rotation.y=angle; group.scale.setScalar(size);
        group.userData.sight=kind;
        const put=([f,px,py,pz,k,turn])=>{
          const id=KEY(f); if(!M.geo[id])return;
          const m=new THREE.Mesh(M.geo[id],material(id)); m.position.set(px,py,pz);
          m.rotation.y=turn; m.scale.setScalar(k); m.castShadow=m.receiveShadow=true;
          // Architectural remains, like all sights, are scenery only and never pickable.
          m.raycast=()=>{}; group.add(m); return m;
        };
        put([kind,0,0,0,1,0]); details(group,kind,put);
        tile.mesh.add(group);
      });
    };
  }

  // Hand-drawn alignments from helpers/maps/layouts.json. Geographic control points are in
  // degrees. Cell coordinates at the dam are registration marks for the two separate outlets.
  const lineToCells=pts=>pts.map(([x,y])=>[(x-42.3)*111.32*Math.cos(15.05*Math.PI/180)/3,(17.65-y)*110.9/3]);
  const streams=[[[44.55,14.8],[44.85,15.05],[45.05,15.3],[45.4,15.42],[45.9,15.5],[46.3,15.7]],[[47.6,15.7],[48.2,15.95],[48.7,15.95],[49.3,16.1]],[[44.2,15.7],[44.6,16.1],[45.1,16.2],[45.6,16.15]]].map(lineToCells);
  const trail=lineToCells([[48.2,14.05],[47.4,14.7],[47,15.3],[45.95,14.85],[45.6,15.35],[44.95,16.05],[44.9,16.6],[44.2,17.2]]);
  if (typeof THREE !== 'undefined' && typeof document !== 'undefined') {
    const T = THREE, here = () => typeof MAPD !== 'undefined' && MAPD && MAPD.id === ID, Texture = T.CanvasTexture, hash = (i, j) => { const v = Math.sin(i * 127.1 + j * 311.7) * 43758.5453; return v - Math.floor(v); };
    const soft = (x, y) => { const i = Math.floor(x), j = Math.floor(y), e = t => t * t * (3 - 2 * t), a = e(x - i), b = e(y - j), p = hash(i, j), q = hash(i + 1, j), r = hash(i, j + 1), s = hash(i + 1, j + 1); return p + (q - p) * a + (r - p) * b + (p - q - r + s) * a * b; };
    const cloud = (x, y) => soft(x * 0.23, y * 0.23) * 0.5 + soft(x * 0.7 + 9, y * 0.7) * 0.32 + soft(x * 2.1, y * 2.1 + 5) * 0.18, clamp = v => Math.max(0, Math.min(1, v));
    const near = (line, x, y) => { let b = 1e9; for (let i = 0; i + 1 < line.length; i++) { const [ax, ay] = line[i], [bx, by] = line[i + 1], dx = bx - ax, dy = by - ay, t = clamp(((x - ax) * dx + (y - ay) * dy) / (dx * dx + dy * dy)); b = Math.min(b, Math.hypot(x - ax - dx * t, y - ay - dy * t)); } return b; };
    const paint = cv => {
      const M=MAPS[ID];
      if(scenery.plate && cv.width===M.W*10 && scenery.plate.naturalWidth>=M.W*15){
        cv.width=M.W*15; cv.height=M.H*15;
      }
      const R = cv.width / M.W, g = cv.getContext('2d'), G = [], cells = atob(M.g); for (let i = 0; i < cells.length; i += 2) for (let k = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); k < n; k++) G.push(v);
      if (scenery.plate) {
        g.save();g.imageSmoothingEnabled=true;g.imageSmoothingQuality='high';
        g.drawImage(scenery.plate,0,0,cv.width,cv.height);
        g.restore();
        scenery.drawn=cv;
      } else {
      const S = 5, W = M.W * S, H = M.H * S, m = document.createElement('canvas'); m.width = W; m.height = H; const q = m.getContext('2d'), im = q.createImageData(W, H), D = im.data, land = M.p.map(p => PROV_LAND[ID][p.n]);
      // how far each cell is from the coast, for the pale shore
      const sea = new Float32Array(M.W * M.H).fill(99), line = []; for (let k = 0; k < G.length; k++) if (G[k] === 0) { sea[k] = 0; line.push(k); } for (let h = 0; h < line.length; h++) { const k = line[h]; if (sea[k] > 4) break; for (const o of [1, -1, M.W, -M.W]) if (sea[k + o] > sea[k] + 1) { sea[k + o] = sea[k] + 1; line.push(k + o); } }
      const put = (o, r, gg, b, a) => { const A = D[o + 3] / 255, t = a + A * (1 - a); if (t <= 0) return; D[o] = (r * a + D[o] * A * (1 - a)) / t; D[o + 1] = (gg * a + D[o + 1] * A * (1 - a)) / t; D[o + 2] = (b * a + D[o + 2] * A * (1 - a)) / t; D[o + 3] = t * 255; };
      const mists=[[45,81],[54,52]];
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const X = (x + 0.5) / S, Y = (y + 0.5) / S, k = (Y | 0) * M.W + (X | 0), v = G[k]; if (!v) continue; const o = (y * W + x) * 4; if (v === 255) { const c = steppe(X, Y), b = clamp((2.6 - sea[k]) / 2) * 0.8; put(o, c[0] + (232 - c[0]) * b, c[1] + (214 - c[1]) * b, c[2] + (174 - c[2]) * b, 1); continue; } const L = land[v - 1], p = M.p[v - 1], n = cloud(X, Y), town = clamp((Math.hypot(X - p.lx, Y - p.ly) - 1.3) / 1.6);
        if (sea[k] < 3) put(o, 238, 222, 184, clamp((2.6 - sea[k]) / 2) * 0.62 * (0.6 + 0.6 * n)); // a pale beach
        const fade=.28+.72*town;
        if(L==='yemterrace') {
          const ridge=Math.sin(.174*X+.029*Y)+.67*Math.sin(.192*Y-.15*X)+1.8*soft(X*.08,Y*.09);
          const t=(ridge*2.52+X*.13+Y*.19+31)%1;
          if(t<.19)put(o,56,49,32,fade*.48);
          else if(t<.34)put(o,188,158,91,fade*.39);
          else put(o,95,139,57,fade*.33);
        }
        if(L==='yemplateau')put(o,195,126,69,Math.max(0,n-.42)*.65);
        if(L==='yemcliff'||L==='yemchannel'||L==='yemlava') {
          const f=Math.pow(Math.max(0,Math.cos(Y*2.9-X*.8+13*soft(.07*X,.11*Y))),4);
          put(o,72,43,40,(.13+f*.24)*fade);
          if(n>.58)put(o,217,154,105,(n-.58)*fade);
        }
        if(L==='yemsand') {
          const dune=Math.sin(Y*1.98+X*.71+7*soft(X*.09,Y*.08));
          if(dune>0)put(o,255,216,145,dune*.19*fade);
          else put(o,125,69,35,-dune*.14*fade);
        }
        if(L==='yemoasis') {
          const dry=p.n==='Marib'?clamp((X-129)/14):p.n==='Shibam'?clamp((Math.abs(Y-60+.125*(X-222))-4)/11):0;
          if(dry>0)put(o,184+44*n,108+61*n,64+53*n,.95*dry);
          const a=(X*.76+Y*.38),b=(Y*.62-X*.31);
          const stripe=hash(Math.floor(a),Math.floor(b/4));
          const edge=a-Math.floor(a)<.11||b-4*Math.floor(b/4)<.14;
          if(edge)put(o,193,177,101,.46*(1-dry)*fade);
          else put(o,43+94*stripe,84+94*stripe,36+15*stripe,.55*(1-dry)*fade);
        }
        // A thin still veil below each of the western ridges.
        for(const [u,v] of mists){
          const r=((X-u)/15)**2+((Y-v-1.65*Math.sin(.29*X))/3.4)**2;
          if(r<2)put(o,184,203,212,.14*clamp(1-r*.5)*(.72+.43*n));
        }
      }
      q.putImageData(im, 0, 0); g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high'; g.drawImage(m, 0, 0, cv.width, cv.height);
      }
      g.save(); g.lineCap = g.lineJoin = 'round';
      g.scale(R,R);
      const path=pts=>{
        g.beginPath();g.moveTo(...pts[0]);
        for(let i=1;i<pts.length-1;i++){
          const [x,y]=pts[i],b=pts[i+1];
          g.quadraticCurveTo(x,y,(x+b[0])/2,(y+b[1])/2);
        }
        g.lineTo(...pts[pts.length-1]);
      };
      const stroke=(pts,w,c)=>{path(pts);g.strokeStyle=c;g.lineWidth=w;g.stroke();};
      // Wandering dry beds with broken banks, gravel and a tapered end.
      const wash=(pts,s,flow)=>{
        const mid=[],a=[],b=[];
        for(let i=1;i<pts.length;i++){
          const [x,y]=pts[i-1],dx=pts[i][0]-x,dy=pts[i][1]-y,len=Math.hypot(dx,dy),N=Math.ceil(len*3);
          for(let j=0;j<N;j++){
            const t=j/N,f=(i-1+t)/(pts.length-1),r=(.37+.78*soft((x+t*dx)*.34,(y+t*dy)*.38))*s*Math.min(1,10*f,9*(1-f));
            const bend=(soft(i*6+t*6,17)-.5)*1.34;
            const pos=k=>[x+t*dx-(k+bend)*dy/len,y+t*dy+(k+bend)*dx/len];
            a.push(pos(r*(.6+.77*hash(i,j)))); b.push(pos(-r*(.54+.8*hash(j,i))));
            mid.push(pos(0));
          }
        }
        g.fillStyle='#d2b583dd';path([...a,...b.reverse()]);g.closePath();g.fill();
        stroke(mid,.44*s,'#edcf99cc');
        for(let i=0;i<mid.length;i++){
          const [u,v]=mid[i];
          for(let j=0;j<4;j++){
            const r=.03+.14*hash(i+2,j+22);
            g.fillStyle=j%2?'#8d5d3366':'#f8e2acbb';g.beginPath();
            g.arc(u+s*(hash(i,j)-.5)*1.37,v+s*(hash(j+77,i)-.5)*1.41,r,0,7);g.fill();
          }
        }
        if(flow){
          const wet=mid.slice(3,Math.floor((mid.length-1)*flow));
          stroke(wet,.68*s,'#385849bd');stroke(wet,.48*s,'#257f87');stroke(wet,.135*s,'#89c7bd');
        }
      };
      wash(streams[2],.81,.89);wash(streams[1],1.04,.96);
      const trunk=[...streams[0].slice(0,2),[99,85],[104.5,80.5],...streams[0].slice(3)];
      wash(trunk,1.32,.376);
      // Trace both channels from the same curves as the cut stone embankments.
      const canals=waterlines();
      const headrace=(samples,seed)=>{
        const at=(i,k)=>{
          const [u,v]=samples[i],next=samples[Math.min(i+1,samples.length-1)],prev=samples[Math.max(i-1,0)];
          const dx=next[0]-prev[0],dz=next[1]-prev[1],l=Math.hypot(dx,dz)||1;
          const w=.934+.142*soft(.083*i,seed)+.027*hash(i,seed);
          return [u-k*w*dz/l,v+k*w*dx/l];
        };
        for(const [r,c] of [[1.49,'#5844253b'],[.94,'#856443'],[.73,'#bea671'],[.575,'#244542'],[.5,'#1c6463'],[.406,'#23797a'],[.29,'#298b8a']]){
          const left=samples.map((p,i)=>at(i,-r)),right=samples.map((p,i)=>at(i,r));
          path([...left,...right.reverse()]);g.closePath();g.fillStyle=c;g.fill();
        }
        for(let i=0;i<samples.length-2;i++){
          for(const sign of [-1,1]){
            const [u,v]=at(i,sign*(.63+.29*hash(i,seed+sign)));
            const k=.04+.16*hash(seed+i,sign*9);
            g.fillStyle=hash(i,sign)>.56?'#edd394bb':'#714229aa';
            g.beginPath();g.ellipse(u,v,k,k*.77,.05*i,0,7);g.fill();
          }
          if(hash(i,seed)>.3){
            const k=.42*(2*hash(seed,i)-1);
            stroke([at(i,k),at(i+2,k-.04)],.033+.04*hash(i+25,seed),i%2?'#95e2d5b3':'#174b6344');
          }
        }
        stroke(samples.map((p,i)=>at(i,-.42)),.049,'#8ccac18a');
        for(let i=1;i<samples.length-4;i++){
          const k=.36*(hash(15+i,seed+31)*2-1);
          if(i%4!==2)stroke([at(i,k),at(i+1,k+.073),at(i+3,k+.02)],.04,i%3?'#d7f9e5a1':'#00293c62');
          if(i<16||i>samples.length-33){
            const [x,z]=at(i,.89*k);
            g.fillStyle='#dbe4c5ae'; g.beginPath();g.ellipse(x,z,.038,.066,i*.9,0,7);g.fill();
          }
        }
      };
      canals.forEach((c,i)=>headrace(c,67+i*4));
      // Shallow diversions through the patchwork. No additional ship routes.
      const laterals=[
        [[116.5,70],[112.4,66.7],[112,62.4],[116,55.9],[120,55]],
        [[122.2,60.5],[128,57],[130.3,59],[135,61.2]],
        [[124.8,61.2],[123,65],[124.8,71.3],[128.6,72.5]],
        [[120,88.4],[116,90.2],[112.5,94.1],[112,102.1],[116.5,102.2]],
        [[127.8,97],[125.8,99.4],[121,99.7],[119.8,103],[119.4,107.2]],
        [[127,94.7],[135.4,90.4],[137.7,91.2]]
      ];
      for(const branch of laterals){
        // Make the side ditches run into planted headlands. Fade the last
        // stretch into two narrow, shallow furrows.
        const [x,z]=branch[branch.length-1],[u,w]=branch[branch.length-2];
        const a=Math.atan2(z-w,x-u);
        for(let j=0;j<65;j++){
          const angle=hash(j+43,x)*Math.PI*2,len=.13+1.07*Math.sqrt(hash(17+j,z));
          const dx=x+len*Math.cos(angle),dz=z+len*Math.sin(angle);
          g.beginPath();g.ellipse(dx,dz,.14+.23*hash(x,j),.08+.13*hash(z,j+6),a+.3,0,7);
          g.fillStyle=['#47702f83','#91a74682','#212e0e6b','#a9a04c81'][j%4];g.fill();
        }
        stroke(branch,.49,'#969759');stroke(branch,.32,'#224d42');stroke(branch,.152,'#609e8c');
        for(const sign of [-1,1])stroke([[x,z],[x+.7*Math.cos(a+.5*sign),z+.7*Math.sin(a+.5*sign)]],.115,'#31594abb');
      }
      // Widen the flood upstream of the bank, tapering it where the wadi narrows.
      const head=[[92,94.8],[93.8,91.1],[96,88.2],[97.3,85.2],[96.7,83.2],[98.6,81.3],[98,79],[99.6,77.4],[101.5,77],[103.7,78.8],[104.2,83],[102.7,84.7],[100.8,84.1],[99.2,86.4],[97.6,87.2],[96.4,89.7],[92,94.8]];
      path(head);g.closePath();
      const pool=g.createLinearGradient(96,78,104,82);pool.addColorStop(0,'#1f6064');pool.addColorStop(.55,'#237c82');pool.addColorStop(1,'#288788');
      g.lineWidth=.72;g.strokeStyle='#c1a579';g.stroke();g.lineWidth=.36;g.strokeStyle='#499698';g.stroke();g.fillStyle=pool;g.fill();
      g.save();g.clip();g.lineWidth=.045;
      for(let a=0;a<380;a++){
        const x=94.4+hash(5,a)*10,z=76+hash(a,9)*14;
        stroke([[x,z],[x+.12+hash(a,7)*.6,z-.08]],.065,a%2?'#b2dfde55':'#082b3b55');
      }
      g.restore();

      stroke(trail,.66,'#5b40272e');stroke(trail,.39,'#cea57275');
      g.setLineDash([.04,1.46]);stroke(trail,.36,'#ffe29f');
      g.restore();
    };
    refreshPlate=paint;
    T.CanvasTexture = function (cv, ...rest) {
      const isGround=here() && cv && cv.width > MAPD.W * 3 && cv.width / MAPD.W === cv.height / MAPD.H;
      if(isGround) paint(cv);
      const tex=new Texture(cv,...rest);
      if(isGround)scenery.groundTexture=tex;
      return tex;
    };
    T.CanvasTexture.prototype = Texture.prototype;
    // The only sea connection is Aden to Qana. Keep the beads in open water.
    const X0=79,X1=235,Z0=112,Z1=208;
    const roads=()=>{
      const k = 8, cv = document.createElement('canvas'); cv.width = (X1 - X0) * k; cv.height = (Z1 - Z0) * k; const g = cv.getContext('2d'), at = (x, z) => [(x - X0) * k, (z - Z0) * k], P = MAPD.p, W = MAPD.W, H = MAPD.H, port = n => P[P.findIndex(p => p.n === n)];
      const G = [], cells = atob(MAPD.g || ''); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v); const wet = (x, z) => { const a = x | 0, b = z | 0; return a < 0 || b < 0 || a >= W || b >= H ? b >= H : G[b * W + a] === 0; };
      const bead = (x, z, r, a) => { const [u, v] = at(x, z); g.globalAlpha = a; g.fillStyle = '#1a0a30'; g.beginPath(); g.arc(u, v, r * k * 1.5, 0, 7); g.fill(); g.fillStyle = '#ffe2a0'; g.beginPath(); g.arc(u, v, r * k, 0, 7); g.fill(); };
      const road = (a, b, bend, gap, r, al) => { const L = Math.hypot(b[0] - a[0], b[1] - a[1]), n = Math.max(2, Math.round(L / gap)), cx = (a[0] + b[0]) / 2 - (b[1] - a[1]) * bend, cz = (a[1] + b[1]) / 2 + (b[0] - a[0]) * bend, pt = t => [(1 - t) ** 2 * a[0] + 2 * t * (1 - t) * cx + t * t * b[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * cz + t * t * b[1]]; for (let i = 0; i <= n; i++) { const [x, z] = pt(i / n); if (wet(x, z) && wet(x + 0.7, z) && wet(x - 0.7, z)) bead(x, z, r, al * (x < -30 ? Math.max(0, 1 - (-30 - x) / 14) : 1)); } return pt; };
      for(const [a,b] of MAPD.sea || [])road([P[a].lx+.5,P[a].ly+.5],[P[b].lx+.5,P[b].ly+.5],.245,1.9,.25,.91);
      const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 8; const w = X1 - X0, h = Z1 - Z0, m = new T.Mesh(new T.PlaneGeometry(w, h).rotateX(-Math.PI / 2), new T.MeshBasicMaterial({ map: tex, transparent: true, depthWrite: false, opacity: 0.82, fog: true })); m.position.set(X0 + w / 2, 0, Z0 + h / 2); m.renderOrder = 2; m.raycast = () => {}; m.userData.p = -1; m.userData.alive = true; return m;
    };
    // Keep the honey surround quiet. Reuse look.js's cloud and soft.
    const steppe = (x,z) => {
      const broad = cloud(.33*x+27,.33*z+81)-.5, fine = cloud(1.47*x,.75*z)-.5;
      const wind = soft(.113*x+.038*z+broad, .11*z-.081*x+.71*fine)-.5;
      const dust = 44*broad+23*fine+12*wind;
      return [204+dust,163+dust,114+.90*dust];
    };
    // The shelf texture comes from the decoded coastal WebP. Its first row
    // is north (Z = -14). This tint sits below moving waves and reflections.
    // If either the asset or the expected sea shader is missing, leave it alone.
    const dressShelf = (mat, texture) => {
      const anchor = 'col *= 1.0 - 0.17 * g;';
      const source = mat?.fragmentShader || '';
      if (!texture || !mat?.uniforms?.uDist || !source.includes(anchor) ||
          !source.includes('float foam = 0.0, sand = 0.0;') ||
          mat.uniforms.uYemenShelf) return;
      texture.flipY = false;
      texture.encoding = T.LinearEncoding;
      texture.wrapS = texture.wrapT = T.ClampToEdgeWrapping;
      texture.needsUpdate = true;
      mat.uniforms.uYemenShelf = { value: texture };
      mat.fragmentShader = 'uniform sampler2D uYemenShelf;\n' + source.replace(anchor, `
          {
            vec2 shelfUV = (vW.xz + vec2(21.0, 14.0)) / vec2(300.0, 220.0);
            vec4 shelfTex = texture2D(uYemenShelf, shelfUV);
            vec3 c = shelfTex.rgb;
            vec3 rocks = c * (c * (c * 0.305306 + 0.682171) + 0.012523);
            col = mix(col, rocks, shelfTex.a);
            sand *= 1.0 - 0.63 * shelfTex.a;
            foam *= 1.0 - 0.30 * shelfTex.a;
          }
          ${anchor}`);
      mat.needsUpdate = true;
    };
    const beyond = (x0, x1, z0, z1) => {
      const W = MAPD.W, H = MAPD.H, k = 2.6, cv = document.createElement('canvas'), G = [], cells = atob(MAPS[ID].g); for (let i = 0; i < cells.length; i += 2) for (let j = 0, v = cells.charCodeAt(i), n = cells.charCodeAt(i + 1); j < n; j++) G.push(v);
      const land=(x,z)=>{
        if(z>=H)return x<37+.68*(z-H);
        if(x>=W)return z<110-(x-W)*.37;
        if(z<0)return x>-.65*(12-z);
        if(x<0)return z<12+1.54*x || z>155+.86*x;
        return G[Math.floor(z)*W+Math.floor(x)]?1:0;
      };
      const w = cv.width = Math.round((x1 - x0) * k), h = cv.height = Math.round((z1 - z0) * k), g = cv.getContext('2d'), im = g.createImageData(w, h), D = im.data, is = new Float32Array(w * h);
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, e = (soft(X * 0.5, Z * 0.5) - 0.5) * 1.6; is[y * w + x] = land(X + e, Z + e * 0.7); }
      // how deep inland, in steps, for a soft pale shore
      const wide = 5, sum = new Float32Array(w * h), tmp = new Float32Array(w * h); for (let y = 0; y < h; y++) { let a = 0; for (let x = -wide; x < w; x++) { a += (x + wide < w ? is[y * w + x + wide] : is[y * w + w - 1]) - (x - wide - 1 >= 0 ? is[y * w + x - wide - 1] : 0); if (x >= 0) tmp[y * w + x] = a / (wide * 2 + 1); } }
      for (let x = 0; x < w; x++) { let a = 0; for (let y = -wide; y < h; y++) { a += (y + wide < h ? tmp[(y + wide) * w + x] : tmp[(h - 1) * w + x]) - (y - wide - 1 >= 0 ? tmp[(y - wide - 1) * w + x] : 0); if (y >= 0) sum[y * w + x] = a / (wide * 2 + 1); } }
      for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const o = (y * w + x) * 4, q = sum[y * w + x], X = x0 + (x + 0.5) / k, Z = z0 + (y + 0.5) / k, c = steppe(X, Z), b = clamp((0.86 - q) * 3); D[o] = c[0] + (232 - c[0]) * b; D[o + 1] = c[1] + (214 - c[1]) * b; D[o + 2] = c[2] + (174 - c[2]) * b; D[o + 3] = clamp((q - 0.42) * 7) * 255; }
      g.putImageData(im, 0, 0); const tex = new Texture(cv); tex.encoding = T.sRGBEncoding; tex.anisotropy = 4;
      const N = 82, geo = new T.PlaneGeometry(x1 - x0, z1 - z0, N, N).rotateX(-Math.PI / 2), q = geo.attributes.position; geo.translate((x0 + x1) / 2, 0, (z0 + z1) / 2);
      for (let i = 0; i < q.count; i++) { const X = q.getX(i), Z = q.getZ(i), out = Math.max(-X, X - W, -Z, Z - H, 0), r = Math.abs(soft(X * 0.045 + 7, Z * 0.045) - 0.5) * 2, px = Math.max(0, Math.min(w - 1, ((X - x0) * k) | 0)), py = Math.max(0, Math.min(h - 1, ((Z - z0) * k) | 0)); q.setY(i, sum[py * w + px] > 0.98 ? clamp((out - 8) / 40) * (1 - r) * (1 - r) * 15 : 0); }
      geo.computeVertexNormals();
      const m = new T.Mesh(geo, new T.MeshStandardMaterial({ map: tex, roughness: 1, transparent: true, alphaTest: 0.02 })); m.receiveShadow = true; m.renderOrder = 1; m.raycast = () => {}; m.userData.p = -1; return m;
    };
    const add = T.Object3D.prototype.add;
    T.Group.prototype.add = function (...o) {
      const m = o[0];
      if (o.length === 1 && m && here()) {
        if (m.isMesh && Array.isArray(m.material) && m.userData.p === -1 && m.material[0]?.map) return this; // the grey rim: beyond() carries the land on instead
        if (m.isLine && m.material && m.material.isLineDashedMaterial) return this; // the game's own dashed arc over each crossing: the beads show the way instead
        if (m.isMesh && m.material && m.material.uniforms && m.material.uniforms.uDist) try { dressShelf(m.material,scenery.shelf); const L = beyond(-110, 420, -150, 360); L.position.y = 0.37; add.call(this, L); const r = roads(); r.position.y = m.position.y + 0.09; add.call(this, r); } catch (e) { console.warn('Yemen coastline', e); }
      }
      return add.apply(this, o);
    };
  }
})();

// Yemen only: restore the original mobile dock layout overridden by the ornate desktop skin.
(() => {
  if(typeof document==='undefined')return;
  const style=document.createElement('style');
  style.textContent=`
  @media (max-width:860px){
    html[data-campaign=yem] .turnctl{bottom:auto!important}
    html[data-campaign=yem] .inspector,html[data-campaign=yem] body.dock-lift .inspector{top:auto!important;bottom:62px;max-height:min(46vh,calc(100vh - var(--top) - 160px))}
    html[data-campaign=yem] .rail{padding:4px;overflow:visible;background:var(--w-wall) 0 0/64px 128px repeat}
    html[data-campaign=yem] .rail::after,html[data-campaign=yem] .turnctl::after{display:none}
    html[data-campaign=yem] #stabs{flex-direction:row;justify-content:center;gap:14px;padding:0}
    html[data-campaign=yem] #stabs button,html[data-campaign=yem] #stabs button:hover,html[data-campaign=yem] #stabs button[aria-selected=true]{flex:none;width:54px;min-height:52px;padding:6px 0 2px;background-size:54px 52px}
    html[data-campaign=yem] .mapctl{bottom:74px!important}
    html[data-campaign=yem] body.inspecting .mapctl,html[data-campaign=yem] body.drawer-open .mapctl{display:none}
    html[data-campaign=yem] .drawer{top:calc(var(--top) + 84px);bottom:62px}
  }
  @media (max-width:520px){
    html[data-campaign=yem] .topbar{gap:4px 6px;justify-content:space-between;align-content:center;padding:4px 6px}
    html[data-campaign=yem] .brand h1,html[data-campaign=yem] .brand #houseName,html[data-campaign=yem] .brandemb{display:none}
    html[data-campaign=yem] .brand{flex:0 0 auto}
    html[data-campaign=yem] .hud{order:5;flex-basis:100%;min-width:0;justify-content:center}
    html[data-campaign=yem] .hud .res{padding:1px 5px;column-gap:3px}
    html[data-campaign=yem] .status{margin-left:0;gap:4px;font-size:12px}
    html[data-campaign=yem] .turnctl{left:4px;right:4px;width:auto;top:calc(var(--top) + 17px);gap:3px;justify-content:center;padding:3px;min-height:0}
    html[data-campaign=yem] .turnctl .endturn,html[data-campaign=yem] .turnctl .endturn:disabled{min-width:112px;min-height:44px;padding:0 13px;font-size:13px}
    html[data-campaign=yem] .turnctl .die{width:26px;height:26px;padding:4px}
    html[data-campaign=yem] .turnctl .hintbtn{font-size:13px;padding:3px 5px!important}
    html[data-campaign=yem] .mapctl{left:4px;right:4px;max-width:calc(100vw - 8px);width:auto;justify-content:center;gap:3px;transform:none}
    html[data-campaign=yem] .mapctl select{display:block;width:110px;max-width:30vw}
    html[data-campaign=yem] .mapctl button.icon{width:30px}
    html[data-campaign=yem] .drawer{padding-top:14px}
    html[data-campaign=yem] .inspector{max-height:46vh}
  }`;
  document.head.append(style);
})();
