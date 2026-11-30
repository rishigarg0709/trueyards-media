const fs=require('fs'),path=require('path');const {chromium}=require('/opt/npm-tools/node_modules/playwright');
const F=require('path').join(__dirname,'fonts');
const I={
start:`<polygon points="250,180 250,420 450,300" fill="INK"/>`,
sign:`<rect x="190" y="150" width="220" height="290" rx="22" fill="none" stroke="INK" stroke-width="26"/><line x1="240" y1="230" x2="360" y2="230" stroke="INK" stroke-width="22" stroke-linecap="round"/><line x1="240" y1="290" x2="360" y2="290" stroke="INK" stroke-width="22" stroke-linecap="round"/><path d="M235 375 q25 -40 45 0 t45 0 t40 -10" fill="none" stroke="INK" stroke-width="20" stroke-linecap="round"/>`,
maps:`<path d="M150 200 L250 160 L350 200 L450 160 L450 400 L350 440 L250 400 L150 440 Z" fill="none" stroke="INK" stroke-width="24" stroke-linejoin="round"/><line x1="250" y1="160" x2="250" y2="400" stroke="INK" stroke-width="18"/><line x1="350" y1="200" x2="350" y2="440" stroke="INK" stroke-width="18"/><circle cx="300" cy="300" r="34" fill="INK"/>`,
why:`<rect x="165" y="230" width="120" height="220" fill="none" stroke="INK" stroke-width="24"/><rect x="285" y="150" width="150" height="300" fill="none" stroke="INK" stroke-width="24"/><rect x="320" y="200" width="30" height="30" fill="INK"/><rect x="370" y="200" width="30" height="30" fill="INK"/><rect x="320" y="270" width="30" height="30" fill="INK"/><rect x="370" y="270" width="30" height="30" fill="INK"/><rect x="200" y="280" width="50" height="30" fill="INK"/><rect x="200" y="340" width="50" height="30" fill="INK"/>`};
const C={start:['#FFFFFF','#0b0f14','Start here'],sign:['#FFD23F','#1A1400','Before You Sign'],maps:['#FF4B3E','#FFFFFF','Hidden Maps'],why:['#28C39D','#06120E','Why India']};
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const k of Object.keys(C)){const [col,ink,label]=C[k];
const html=`<html><head><style>@font-face{font-family:PM;src:url(file://${F}/IBMPlexMono-Bold.ttf)}*{margin:0}body{width:1080px;height:1920px;background:#0b0f14;display:flex;align-items:center;justify-content:center}
.c{width:780px;height:780px;border-radius:50%;background:${col};display:flex;align-items:center;justify-content:center}
.l{position:absolute;top:1360px;width:100%;text-align:center;color:#fff;font:34px PM;letter-spacing:.2em;text-transform:uppercase}</style></head>
<body><div class="c"><svg width="700" height="700" viewBox="0 0 600 600">${I[k].replace(/INK/g,ink)}</svg></div></body></html>`;
await p.setContent(html,{waitUntil:'load'});await p.evaluate(()=>document.fonts.ready);
await p.screenshot({path:`${require('path').resolve(__dirname,'../../brand')}/profile/series/highlight-${k}.jpg`,type:'jpeg',quality:95});}
await b.close();})();
