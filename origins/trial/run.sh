#!/bin/bash
# 6,000 simulated matches: today's three origins, four, six, and six with four or three open in each match's shop.
# Creatures that do not exist yet are numbers only (candidates.js). Run it from any folder; it writes to ./trial-out/.
here=$(cd "$(dirname "$0")" && pwd); mkdir -p trial-out
export here
export F1=sumer,marshes,arabia,persia F2=headwaters,mesopotamia,persia,sumer F3=arabia,sumer,mesopotamia,marshes F4=persia,headwaters,mesopotamia,arabia F5=mesopotamia,headwaters,sumer,arabia F6=marshes,persia,arabia,headwaters
export T1=sumer,marshes,arabia T2=headwaters,mesopotamia,persia T3=arabia,sumer,mesopotamia T4=persia,headwaters,arabia T5=mesopotamia,headwaters,sumer T6=marshes,persia,arabia
run(){ local line=$1 open= v; case $1 in open4) line=six; v=F$2; open=${!v};; open3) line=six; v=T$2; open=${!v};; esac
  LINE=$line OPEN=$open node --import "$here/hook.mjs" "$here/play.mjs" --games "${GAMES:-100}" --map $2 --star $3 --seed $4 > trial-out/$1-m$2-s$4.txt 2>&1; }
export -f run
for seed in 11 12; do for m in 1 2 3 4 5 6; do s=2; [ $m = 1 ] && s=0; for l in old four six open4 open3; do echo $l $m $s $seed; done; done; done | xargs -P 3 -L 1 bash -c 'run "$@"' _
python3 "$here/sum.py"
