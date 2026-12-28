#!/bin/bash
# Copies the loader and every champion named in finished.js, and nothing else, into another copy of Concord:  tolive.sh /path/to/concord
cd "$(dirname "$0")/../../.."; L=$1
for f in finished.js newcomers.js newcomers.mjs solids.js forms.js champions/kit.js; do mkdir -p $L/origins/$(dirname $f); cp origins/$f $L/origins/$f; done
for id in $(grep -oE "champions/[a-z]+\.js" origins/finished.js | sed 's/.*\///;s/\.js//'); do mkdir -p $L/origins/{art,sounds,ranks,models}; cp origins/champions/$id.js $L/origins/champions/; cp origins/models/$id.glb $L/origins/models/; cp origins/ranks/$id-[23].glb $L/origins/ranks/; cp origins/sounds/$id.mp3 $L/origins/sounds/; cp origins/art/$id.webp origins/art/$id-spell.webp origins/art/$id-[123].jpg $L/origins/art/; done
