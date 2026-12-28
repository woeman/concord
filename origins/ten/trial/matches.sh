#!/bin/bash
# Whole matches, scripted player against Agora's rivals. matches.sh WAY...: now (Agora's three origins), 3, 4, 5 or 10 origins open.
# GAMES a map and seed, SEEDS, OUT folder. Matches 5 to 9 have no layer of their own yet, so they are played with match 2's rules.
cd "$(dirname "$0")/.."; export OUT=${OUT:-/tmp/ten} GAMES=${GAMES:-50}; mkdir -p $OUT
one(){ local way=$1 home=$2 seed=$3 map=2 star=2 open=match join=1
  case $home in 1) map=1; star=0;; 3) map=4;; 4) map=3;; 10) map=6;; esac
  case $way in now) join=0;; 3) ;; 10) open=all;; *) open=$(node -e "import('./origins.js').then(({OPEN:o})=>{const h=$home,a=[...o[h]];for(let i=1;a.length<$way;i++){const k=o[(h+2*i)%10+1][0];if(!a.includes(k))a.push(k)}console.log(a.join())})");; esac
  JOIN=$join LANDS=$open node --import ./trial/hook.mjs ../trial/play.mjs --home $home --games $GAMES --map $map --star $star --seed $seed > $OUT/$way-h$home-s$seed.txt 2>&1; }
export -f one
for s in ${SEEDS:-21 22}; do for w in "$@"; do for h in 1 2 3 4 5 6 7 8 9 10; do echo $w $h $s; done; done; done | xargs -P 4 -L 1 bash -c 'one "$@"' _
python3 trial/sum.py $OUT "$@"
