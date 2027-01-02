"""The writing on the black stone at Dhiban: the real opening of Mesha's inscription (KAI 181, lines 1 to 3), in the Moabite
letters it was cut in, words parted by points. Our lines are shorter than the stone's own, so that it can be read at a distance.
"I am Mesha, son of Kemoshyat, king of Moab, the Dibonite. My father was king over Moab thirty years, and I became king after my
father. And I made this high place for Kemosh in Qarhoh." The end of his father's name is broken on the stone.
    python3 build/mesha.py <NotoSansPhoenician font>
"""
import sys, textwrap
from PIL import Image, ImageDraw, ImageFont
L = dict(zip("'bgdhwzxyklmnspcqrSt", '𐤀𐤁𐤂𐤃𐤄𐤅𐤆𐤇𐤉𐤊𐤋𐤌𐤍𐤎𐤐𐤑𐤒𐤓𐤔𐤕')); L['o'] = '𐤏'
T = "'nk mSo bn kmSyt mlk m'b hdybny 'by mlk ol m'b SlSn St w'nk mlkty 'xr 'by w'oS hbmt z't lkmS bqrxh"
W, H, size = 512, 1024, 88; f = ImageFont.truetype(sys.argv[1], size); im = Image.new('L', (W, H)); d = ImageDraw.Draw(im)
s = '·'.join(T.split())+'·'; n = 10; rows = [s[i:i+n] for i in range(0, len(s), n)]
for r, row in enumerate(rows):
    for c, ch in enumerate(row):   # right to left, each letter in its own place
        x = W-28-(c+.5)*(W-56)/n; y = 24+(r+.5)*(H-48)/len(rows)
        if ch == '·': d.ellipse((x-4, y-4, x+4, y+4), fill=255)
        else: b = d.textbbox((0, 0), L[ch], font=f); k = Image.new('L', (b[2]-b[0]+4, b[3]-b[1]+4)); ImageDraw.Draw(k).text((2-b[0], 2-b[1]), L[ch], font=f, fill=255); m = min(1, 42/k.width, 74/k.height); k = k.resize((max(1, int(k.width*m)), max(1, int(k.height*m)))); im.paste(k, (int(x-k.width/2), int(y-k.height/2)))
im.resize((256, 512), Image.LANCZOS).save('mesha.webp', quality=80); print(len(rows), 'rows')
