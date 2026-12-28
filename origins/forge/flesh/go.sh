# go.sh WHO STAR "views": carve, put on the skeleton, and look. WHO is bull, cedar, kark or tep.
# First unpack Agora's own model beside bull/: node ../bull/plain.mjs <agora .glb> ../bull/<name below>
W=$1; S=$2; V=${3:-20,6,0,-.02,2.4;-55,8,0,.0,2.4;10,3,0,.6,.9}
case $W in
 bull)  ID=kusarikku; T=k$S; FROM=p$S;;
 cedar) ID=humbaba;   T=h$S; FROM=humbaba-$S;;
 kark)  ID=karkadann; T=k$S; FROM=kark-$S; export GROW=1.2;;
 tep)   ID=tepegoz;   T=t1;  FROM=tep;;
esac
python3 $W.py $S 2>&1 | grep -v "^Info\|^$\|bake" | tail -${T_:-25} && WHO=$ID node build.mjs ../bull/$FROM.glb $T m$T.glb && python3 ../bull/shot.py -- m$T-plain.glb s$T.jpg "$V" 2>&1 | grep -i "error"; ls -la s$T.jpg
