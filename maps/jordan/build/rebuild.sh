#!/bin/bash
# the whole land from nothing:  bash rebuild.sh <scratch folder>      about 10 minutes. The models are made apart, see models/make.py
set -e; cd "$(dirname "$0")"; python3 board.py board.json "$1/b.png" > "$1/board.txt"; python3 terrain.py "$1"; cp seats-last.json "$1/seats.json"; python3 finish.py "$1"; cp seats-last.json "$1/seats.json"; python3 shore.py "$1"; python3 paint_ground.py "$1" ../land; python3 place.py "$1" ../land
node ../../iran/build/make.mjs words.mjs board.json ../map.js "Moab, for Vassalia"
