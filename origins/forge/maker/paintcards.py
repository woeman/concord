# python paintcards.py id painting "x,y,s;x,y,s;x,y,s" "x,y,s" : cards cut from a painting (left, top, side, in parts of its width)
import sys,os;from PIL import Image as I
i,p,c,sp=sys.argv[1:5];m=I.open(p).convert('RGB');w=m.width;O=os.path.dirname(os.path.abspath(__file__))+'/../../art/'
def cut(t,n):x,y,s=[float(q)*w for q in t.split(',')];return m.crop((int(x),int(y),int(x+s),int(y+s))).resize((n,n),1)
L=[cut(t,512) for t in c.split(';')]
for k,q in enumerate(L):q.save(f'{O}{i}-{k+1}.jpg',quality=88)
z=cut(sp,256);z.save(f'{O}{i}-spell.webp',quality=86);o=I.new('RGB',(1792,512));[o.paste(q,(k*512,0)) for k,q in enumerate(L)];o.paste(z,(1536,0));o.save('cards.jpg')
