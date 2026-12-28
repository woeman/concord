#!/bin/bash
# Every bonus and pair measured, four at a time. V='{"sumer":{"v":[0,0.1,0.2,0.3]}}' tries other numbers. N: fights a cell.
cd "$(dirname "$0")/.."; for k in ${@:-sumer hittites persians nabataeans sheba moab palmyra israel babylon phoenicia epic stone return incense}; do echo $k; done |
  xargs -P 4 -I{} env ONLY={} node --import ./trial/hook.mjs trial/bonus.mjs ${N:-1000}
