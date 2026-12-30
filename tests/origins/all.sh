#!/bin/bash
# Many shops, few matches each, all processors at once: tests/origins/all.sh MODE [draws] [matches a draw]. Anything set in front (OLD=1, CAST=1) is passed on.
cd "$(dirname "$0")/../.."; D=$(mktemp -d); export MODE=$1 G=${3:-10} D
seq 1 ${2:-48} | xargs -P $(nproc) -I{} bash -c 'DRAW={} node --import ./tests/origins/hook.mjs tests/origins/play.mjs --games $G > $D/{} 2>&1'
node -e '
const fs=require("fs"),D=process.argv[1],o={games:0,wins:0,rounds:0,three:0,two:0,four:0,six:0},m={lit:{},rlit:{},rwin:{},at:{},ratt:{},pairs:{},rpairs:{}};let bad=0;
for(const f of fs.readdirSync(D)){const l=fs.readFileSync(D+"/"+f,"utf8").split("\n").find(x=>x.startsWith("{\"games"));if(!l){bad++;console.log("FAILED",f,fs.readFileSync(D+"/"+f,"utf8").slice(0,900));continue}const j=JSON.parse(l);for(const k in o)o[k]+=j[k]||0;for(const k in m)for(const x in j[k]||{})m[k][x]=(m[k][x]||0)+j[k][x]}
const p=(x,n=o.games)=>Math.round(100*x/n)+"%",se=Math.round(196*Math.sqrt(o.wins/o.games*(1-o.wins/o.games)/o.games));
console.log(process.env.FOES||"",process.env.MODE,process.env.OLD?"as it was":"",": won",p(o.wins),"give or take",se,"of",o.games,"·",(o.rounds/o.games).toFixed(1),"rounds · three-stars",(o.three/o.games).toFixed(2),"· at 4+",(o.four/o.games).toFixed(2),"· at 6",(o.six/o.games).toFixed(2),bad?"· FAILED "+bad:"");
for(const k of ["at","pairs","ratt","rpairs","rwin"])if(Object.keys(m[k]).length)console.log("  ",{at:"you, steps lit at the end",pairs:"your pairs",ratt:"rivals, steps lit",rpairs:"rival pairs",rwin:"leader had"}[k],Object.entries(m[k]).sort().map(([a,b])=>a+" "+p(b)).join(", "))' $D; rm -r $D
