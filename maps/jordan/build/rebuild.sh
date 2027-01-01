#!/bin/bash
# the whole land from nothing:  bash rebuild.sh <scratch folder>
set -e; cd "$(dirname "$0")"; python3 board.py board.json "$1/b.png" > "$1/board.txt"; python3 terrain.py "$1"
node ../../iran/build/make.mjs words.mjs board.json ../map.js "Moab, for Vassalia"
