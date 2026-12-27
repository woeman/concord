#!/bin/sh
# Rebuilds ../map.js.   sh build.sh <folder of Natural Earth 10m GeoJSON>
cd "$(dirname "$0")" && python3 -I grid.py places.json "$1" /tmp/marshes-grid.json && node ../../iran/build/make.mjs words.mjs /tmp/marshes-grid.json ../map.js "The marshes of southern Iraq: 30 territories in Dhi Qar, Maysan and Basra. Borders, rivers and coast: Natural Earth (public domain)."
python3 -I beyond.py places.json "$1" /tmp/marshes-grid.json ../beyond.js
