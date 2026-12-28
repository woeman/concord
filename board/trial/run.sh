#!/bin/bash
# The whole comparison: every size, the six Middle East matches, GAMES of each for each seed. Writes ./out/, then adds it up.
here=$(cd "$(dirname "$0")" && pwd); export here out=$here/out; mkdir -p "$out"
run(){ [ -s "$out/$1-m$2-s$3.txt" ] && grep -q "^DATA" "$out/$1-m$2-s$3.txt" && return; s=2; # a finished part is kept, so a stopped run can be taken up again
   [ $2 = 1 ] && s=0; SIZE=$1 node --import "$here/hook.mjs" "$here/../../../Agora/tools/playtest-saga.mjs" --games "${GAMES:-100}" --map $2 --star $s --seed $3 > "$out/$1-m$2-s$3.txt" 2>&1; }
export -f run
for seed in ${SEEDS:-21 22}; do for m in 1 2 3 4 5 6; do for z in ${SIZES:-7x8 8x8 9x8 7x10 9x10 7x8+1 7x8+2 9x8+1 9x8+2 9x10+2}; do echo $z $m $seed; done; done; done | xargs -P 4 -L 1 bash -c 'run "$@"' _
node "$here/sum.mjs"
