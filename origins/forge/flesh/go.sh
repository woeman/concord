# go.sh STAR [views] : build and look
python3 bull.py $1 2>&1 | grep -v "^Info\|^$\|bake" | tail -${T:-25} && node build.mjs ../bull/p$1.glb k$1 m$1.glb && python3 ../bull/shot.py -- m$1-plain.glb s$1.jpg "${2:-20,6,0,-.02,2.35;-55,8,0,.0,2.35;10,3,0,.75,.75}" 2>&1 | grep -i "error" ; ls -la s$1.jpg
