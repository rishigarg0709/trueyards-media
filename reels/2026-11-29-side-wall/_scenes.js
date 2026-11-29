const HOOKEV=wt('never');
// ================= SCENES (look F Tokyo Neutral: off-black #111214, white, one soft coral #FF6B57; Inter 600/700, airy spacing) =================
const BG='#111214';const KC='#FFD9D2';
const panel=(sc,src,y,h,pos,ox,oy)=>{const b=frm(sc,src,y,h,pos,ox,oy);mk(sc,'sh',`background:linear-gradient(180deg,${BG} ${y-2}px,rgba(17,18,20,0) ${y+140}px,rgba(17,18,20,0) ${y+h-240}px,${BG} ${y+h}px)`);return b};
const num=(p,css)=>mk(p,'H ts',css+';opacity:0','');
// coral frame corners around a target, drawn on at time a
const ring=(sc,x0,y0,x1,y1)=>{const r=corners(sc,x0,y0,x1,y1,60,7);return (t,a)=>crn(r,t,a)};
// strike line across a text block
const strike=(sc,x,y,len)=>{const l=mk(sc,'',`left:${x}px;top:${y}px;width:0px;height:12px;border-radius:6px;background:#FF6B57;box-shadow:0 2px 14px rgba(0,0,0,.5);transform:rotate(-4deg);transform-origin:0 50%`);return (t,a)=>{l.style.width=(len*eo((t-a)/.28))+'px'}};
// ---------- section diagram: two small plots, one common wall on the plot line ----------
// ground y=1130, plot line x=540, wall x 506..574, house A on the left, house B rises on the right
const GY=1130,WX0=506,WX1=574,WT=520;
const bricks=()=>{let s='';for(let r=0;r<30;r++){const y=WT+r*21;const off=r%2?0:-17;for(let c=-1;c<3;c++){const x=WX0+off+c*34;s+=`<rect x="${x+2}" y="${y+2}" width="30" height="17" rx="2" fill="#9A7466"/>`}}return s};
let DGN=0;const diag=(sc)=>{const id=++DGN;
 const bg=box(sc,'bt',540,900,'50% 60%');bg.im.style.filter='blur(14px) brightness(.42) saturate(.7)';mk(sc,'sh','background:linear-gradient(180deg,rgba(17,18,20,.85) 0%,rgba(17,18,20,.35) 22%,rgba(17,18,20,.35) 58%,#111214 70%)');
 const cam=mk(sc,'',`left:0;top:0;width:1080px;height:1920px;transform-origin:540px 700px`);
 const g=svg(cam,'',`
  <defs><clipPath id="wc${id}"><rect id="wcr" x="${WX0}" y="${GY}" width="${WX1-WX0}" height="0"/></clipPath>
  <clipPath id="bc${id}"><rect id="bcr" x="${WX1}" y="${GY}" width="460" height="0"/></clipPath></defs>
  <line x1="40" y1="${GY}" x2="1040" y2="${GY}" stroke="#fff" stroke-width="5" opacity=".9"/>
  <g id="hA" opacity="0">
   <rect x="150" y="600" width="${WX0-150}" height="${GY-600}" fill="rgba(255,255,255,.10)" stroke="#fff" stroke-width="5"/>
   <line x1="150" y1="776" x2="${WX0}" y2="776" stroke="#fff" stroke-width="5"/><line x1="150" y1="953" x2="${WX0}" y2="953" stroke="#fff" stroke-width="5"/>
   <rect x="215" y="660" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/><rect x="345" y="660" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
   <rect x="215" y="836" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/><rect x="345" y="836" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
   <rect x="215" y="1010" width="80" height="120" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
  </g>
  <g clip-path="url(#wc${id})"><rect x="${WX0}" y="${WT}" width="${WX1-WX0}" height="${GY-WT}" fill="#D9CFC7"/>${bricks()}</g>
  <rect id="half" x="540" y="${WT}" width="${WX1-540}" height="${GY-WT}" fill="#FF6B57" opacity="0"/>
  <g clip-path="url(#bc${id})">
   <rect x="${WX1}" y="600" width="390" height="${GY-600}" fill="rgba(255,255,255,.10)" stroke="#fff" stroke-width="5"/>
   <rect x="690" y="660" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/><rect x="820" y="660" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
   <rect x="690" y="836" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/><rect x="820" y="836" width="90" height="80" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
   <rect x="800" y="1010" width="80" height="120" fill="none" stroke="#fff" stroke-width="4" opacity=".8"/>
  </g>
  <g id="slab" opacity="0"><line id="s1" x1="964" y1="776" x2="964" y2="776" stroke="#FF6B57" stroke-width="12" stroke-linecap="round"/><line id="s2" x1="964" y1="953" x2="964" y2="953" stroke="#FF6B57" stroke-width="12" stroke-linecap="round"/><line id="s3" x1="964" y1="600" x2="964" y2="600" stroke="#FF6B57" stroke-width="12" stroke-linecap="round"/></g>
  <line id="pl" x1="540" y1="${WT-70}" x2="540" y2="${WT-70}" stroke="#FF6B57" stroke-width="7" stroke-dasharray="22 14" style="filter:drop-shadow(0 0 10px rgba(255,107,87,.9))"/>
 `);
 const q=s=>g.querySelector(s);
 const tA=mk(cam,'tagw',`position:absolute;left:150px;top:${GY+26}px;opacity:0`,'Your plot');
 const tB=mk(cam,'tagw',`position:absolute;left:620px;top:${GY+26}px;opacity:0`,"Neighbour's plot");
 const tL=mk(cam,'tag',`position:absolute;left:566px;top:${WT-118}px;opacity:0`,'Plot line');
 const t50=mk(cam,'H',`position:absolute;left:596px;top:${WT+150}px;font-size:84px;color:#FF6B57;opacity:0;text-shadow:0 4px 24px rgba(0,0,0,.8)`,'50%');
 return o=>{ // o: {A,wall,line,half,B,slab,s,ox,oy,ty,tags}
  q('#hA').setAttribute('opacity',o.A==null?1:o.A);
  const wh=(GY-WT)*cl(o.wall==null?1:o.wall);q('#wcr').setAttribute('y',GY-wh);q('#wcr').setAttribute('height',wh);
  const pl=cl(o.line||0);q('#pl').setAttribute('y2',WT-70+(GY+80-(WT-70))*pl);tL.style.opacity=cl(pl*4);
  q('#half').setAttribute('opacity',.8*cl(o.half||0));t50.style.opacity=o.n50==null?cl((o.half||0)*2):o.n50;
  const bh=(GY-600+4)*cl(o.B||0);q('#bcr').setAttribute('y',GY-bh);q('#bcr').setAttribute('height',bh);
  const sp=cl(o.slab||0);q('#slab').setAttribute('opacity',sp>0?1:0);['#s1','#s2','#s3'].forEach((s,i)=>{const p=eo(sp*1.4-i*.2);q(s).setAttribute('x2',964-(964-548)*p)});
  tA.style.opacity=o.tags==null?1:o.tags;tB.style.opacity=o.tags==null?1:o.tags;
  cam.style.transformOrigin=`${o.ox||540}px ${o.oy||800}px`;cam.style.transform=`scale(${o.s||1}) translateY(${o.ty||0}px)`;
 }};
// 1. HOOK (frame 0): real Delhi lane, the bare brick side wall towering over painted, tiled fronts; push-in toward the brick; BIG hook text on frame 0 (D73)
const WWX=560,WWY=0;
add(0,sc=>{const b=box(sc,'ww',WWX,WWY,'50% 50%');b.im.style.filter='brightness(1.1) saturate(1.1) contrast(1.04)';
 const R=corners(b,385,550,725,810,54,6);
 mk(sc,'sh','background:linear-gradient(180deg,rgba(17,18,20,.5) 0%,rgba(17,18,20,.12) 26%,rgba(17,18,20,0) 40%)');
 const h=mk(sc,'HK ts','left:64px;top:250px;width:960px','<div style="font-size:92px;line-height:1.05;white-space:nowrap">Why is this wall</div><div style="font-size:178px;line-height:1.0;margin-top:14px"><span class="hl">NEVER</span></div><div style="font-size:140px;line-height:1.0;margin-top:14px;white-space:nowrap">painted?</div>');
 const t1=wt('the',2)-.15;
 return t=>{const p=eio(t/3.6);b.style.transform=`scale(${1.3+.12*p})`;const qq=eo(t/.16);h.style.transform=`scale(${1.06-.06*qq})`;h.style.transformOrigin='0 50%';h.style.opacity=1-cl((t-t1)/.15);crn(R,t,-.3);R.forEach(e=>e.style.opacity=.95)}});
// 2. Painted fronts (same lane, right side tiles and blue trim). "The front gets tiles, paint, a nameplate."
add(wt('the',2)-.1,sc=>{const b=box(sc,'ww',900,800,'50% 50%');b.im.style.filter='brightness(1.08) saturate(1.08)';mk(sc,'sh','background:'+GB(54));
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['The',wt('the',2)],['front',wt('front')]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:108px',[['Tiles.',wt('tiles')],['Paint.',wt('paint')],['\n'],['Nameplate.',wt('nameplate'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.55+.1*eio(t/2.8)}) translateX(${-40+40*eio(t/2.8)}px)`;rv(k,t);rv(h,t)}},true);
// 3. Bare brick (real photo, bright sky). "The side? Bare brick."
add(wt('the',3)-.1,sc=>{const b=box(sc,'h1',540,1500,'50% 100%');b.im.style.filter='brightness(1.06) saturate(1.06)';mk(sc,'sh','background:linear-gradient(180deg,rgba(17,18,20,.55) 0%,rgba(17,18,20,0) 18%)');
 const k=T(sc,'K ts','left:72px;top:330px;color:#fff',[['The',wt('the',3)],['side?',wt('side',2)]]);
 const h=T(sc,'H ts','left:70px;top:390px;width:960px;font-size:150px',[['Bare',wt('bare')],['\n'],['brick.',wt('brick'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.04+.1*eio(t/1.8)}) translateY(${-60*eio(t/1.8)}px)`;rv(k,t);rv(h,t)}},true);
// 4. Unfinished brick bays (real). "Looks like the owner ran out of money. Mostly... that's not it." (strike on "not")
add(wt('looks')-.1,sc=>{const b=panel(sc,'gt',220,1080,'50% 50%',540,540);b.im.style.filter='brightness(1.08) saturate(1.04)';
 const b0=wt('looks')-.1;
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:104px',[['Ran',wt('ran')],['out',wt('out')],['of',wt('of',2)],['\n'],['money?',wt('money')]]);
 const S1=strike(sc,62,1448,370);
 const n=T(sc,'H ts','left:70px;top:1440px;width:960px;font-size:104px;padding-left:470px',[['Not',wt('not'),'hl',1],['it.',wt('it')]]);
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['Looks',wt('looks')],['like',wt('like')]]);
 return t=>{b.im.style.transform=`scale(${1.08+.12*eio(t/2.9)})`;rv(h,t);rv(k,t);S1(t,wt('mostly')-b0+.1);rv(n,t);b.style.filter=t>wt('mostly')-b0?`saturate(${1-.5*eo((t-(wt('mostly')-b0))/.4)})`:'none'}},true);
// 5. Dense colony rooftops, built wall to wall (real). "In planned colonies, small plots are built wall to wall."
add(wt('in')-.1,sc=>{const b=panel(sc,'city',220,1100,'50% 50%',540,550);b.im.style.filter='brightness(1.08) saturate(1.06)';
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['Planned',wt('planned')],['colonies',wt('colonies')]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:108px',[['Small',wt('small')],['plots:',wt('plots')],['\n'],['wall',wt('wall',2),'hl',1],['to',wt('to')],['wall.',wt('wall',3),'hl',1]]);
 return t=>{b.im.style.transform=`scale(${1.12+.06*eio(t/3.3)}) translateX(${50-100*eio(t/3.3)}px)`;rv(k,t);rv(h,t)}},true);
// 6. Row of houses shoulder to shoulder (real), counter to 300 sq yd. "A Tribune property column says bylaws mostly cover plots up to 300 square yards."
add(wt('a',2)-.1,sc=>{const b=panel(sc,'ns',200,1120,'50% 35%',540,500);b.im.style.filter='brightness(1.1) saturate(1.04)';
 const b0=wt('a',2)-.1;
 const tg=mk(sc,'tagw','left:72px;top:1180px;opacity:0','The Tribune · 2019');
 const k=T(sc,'K ts','left:72px;top:1262px;color:'+KC,[['Bylaws',wt('bylaws')],['mostly',wt('mostly',2)],['cover',wt('cover')]]);
 const pre=T(sc,'H ts','left:70px;top:1310px;width:960px;font-size:92px',[['Plots',wt('plots',2)],['up',wt('up')],['to',wt('to',2)]]);
 const n=num(sc,'left:66px;top:1410px;font-size:150px;letter-spacing:-.03em;white-space:nowrap');
 const tn=wt('three')-b0;
 return t=>{b.im.style.transform=`scale(${1.06+.1*eio(t/5)}) translateY(${-50+60*eio(t/5)}px)`;fade(tg,t,.1,.25,10);rv(k,t);rv(pre,t);n.style.opacity=cl((t-tn+.05)/.12);const v=Math.round(300*eo((t-tn)/.9));n.innerHTML=`<span class="${t>tn+.95?'hl':''}">${v}</span><span style="font-size:76px;font-weight:600;letter-spacing:0"> sq yd</span>`}},true);
// 7. DIAGRAM A: house A stands, the common wall rises on the boundary. "So whoever builds first builds a common wall."
add(wt('so',2)-.1,sc=>{const D=diag(sc);const b0=wt('so',2)-.1;
 const k=T(sc,'K ts','left:72px;top:1300px;color:'+KC,[['Whoever',wt('whoever')],['builds',wt('builds')],['first',wt('first')]]);
 const h=T(sc,'H ts','left:70px;top:1350px;width:960px;font-size:112px',[['Builds',wt('builds',2)],['a',wt('a',3)],['\n'],['common',wt('common'),'hl',1],['wall.',wt('wall',4),'hl']]);
 return t=>{const wa=wt('builds',2)-b0;D({A:eo(t/.4),wall:eio((t-wa)/1.4),tags:cl((t-.3)/.3),s:1.05-.05*eio(t/3),oy:820});rv(k,t);rv(h,t)}},true);
// 8. Real brick wall beside an empty, overgrown plot. "Its centre sits exactly on the plot line..."
add(wt('its')-.1,sc=>{const b=box(sc,'bt',560,760,'50% 50%');b.im.style.filter='brightness(1.1) saturate(1.06)';mk(sc,'sh','background:'+GB(54));
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['Its',wt('its')],['centre',wt('centre')]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:112px',[['Exactly',wt('exactly')],['on',wt('on')],['\n'],['the',wt('the',5)],['plot',wt('plot'),'hl'],['line.',wt('line'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.18+.1*eio(t/1.9)})`;rv(k,t);rv(h,t)}},true);
// 9. DIAGRAM B (tell-a-friend, held): the plot line draws through the wall, the neighbour's half turns coral. "...half of it on the neighbour's land."
add(wt('plot')+.25,sc=>{const D=diag(sc);const b0=wt('plot')+.25;
 const h=T(sc,'H ts','left:70px;top:1350px;width:960px;font-size:100px',[['Half',wt('half'),'hl',1],['of',wt('of',3)],['it',wt('it',2)],['on',wt('on',2)],['\n'],["neighbour's",wt("neighbour's")],['land.',wt('land')]]);
 const k=T(sc,'K ts','left:72px;top:1300px;color:'+KC,[['The',wt('the',5)],['plot',wt('plot')],['line',wt('line')]]);
 return t=>{const th=wt('half')-b0;D({line:eo(t/.55),half:eo((t-th)/.35),s:1.04+.07*eio(t/2.4),oy:700});rv(h,t);rv(k,t)}},true);
// 10. Bricks piled at a doorway (real): the neighbour starts building. "When the neighbour builds, they pay half..."
add(wt('when')-.1,sc=>{const b=box(sc,'bd',540,1150,'50% 50%');b.im.style.filter='brightness(1.08) saturate(1.06)';mk(sc,'sh','background:'+GB(56));
 const b0=wt('when')-.1;
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['Neighbour',wt('neighbour')],['builds',wt('builds',3)]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:118px',[['They',wt('they')],['pay',wt('pay')],['\n'],['half.',wt('half',2),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.2+.12*eio(t/2.2)}) translateY(${-30*eio(t/2.2)}px)`;rv(k,t);rv(h,t)}},true);
// 11. DIAGRAM C: house B rises against the wall, its slabs rest on it (push-in on the wall top). "...and rest their roof on that same wall."
add(wt('and')-.1,sc=>{const D=diag(sc);const b0=wt('and')-.1;
 const h=T(sc,'H ts','left:70px;top:1350px;width:960px;font-size:108px',[['Roof',wt('roof')],['rests',wt('rest')],['on',wt('on',3)],['\n'],['the',wt('that')],['same',wt('same')],['wall.',wt('wall',5),'hl',1]]);
 const ts=wt('roof')-b0;
 return t=>{D({line:1,n50:0,half:1-eo((t-ts)/.6)*.6,B:eio(t/1.1),slab:eo((t-ts)/.9),s:1+.16*eio((t-ts)/1.6),ox:560,oy:560,ty:0});rv(h,t)}},true);
// 12. Back in the lane: the brick wall between painted houses. "So why paint a wall that will end up inside two houses?"
add(wt('so',3)-.1,sc=>{const b=box(sc,'ww',560,640,'50% 50%');b.im.style.filter='brightness(1.08) saturate(1.06)';mk(sc,'sh','background:'+GB(56));
 const k=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['Inside',wt('inside')],['two',wt('two')],['houses',wt('houses',2)]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:140px',[['Why',wt('why')],['paint',wt('paint',2),'hl',1],['\n'],['it?',wt('wall',6)]]);
 return t=>{b.style.transform=`scale(${1.7-.18*eio(t/3.8)})`;rv(k,t);rv(h,t)}},true);
// 13. Brick wall and the empty plot beside it, slow push. "That bare brick isn't unfinished."
add(wt('that',3)-.1,sc=>{const b=box(sc,'bt',600,900,'50% 50%');b.im.style.filter='brightness(1.1) saturate(1.08)';mk(sc,'sh','background:'+GB(56));
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:118px',[['Not',wt("isn't")],['\n'],['unfinished.',wt('unfinished')]]);
 return t=>{b.style.transform=`scale(${1.08+.1*eio(t/2.6)})`;rv(h,t)}},true);
// 14. Loop: the frame-0 lane again, zooming back toward the frame-0 framing. "It's waiting."
add(wt("it's")-.1,sc=>{const b=box(sc,'ww',WWX,WWY,'50% 50%');b.im.style.filter='brightness(1.1) saturate(1.1) contrast(1.04)';mk(sc,'sh','background:'+GB(56));
 const b0=wt("it's")-.1;
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:150px',[["It's",wt("it's")],['\n'],['waiting.',wt('waiting'),'hl',1]]);
 const tg=mk(sc,'tagw','left:72px;top:1210px;opacity:0','Why India looks like this · #10');
 return t=>{const p=eio(t/1.8);b.style.transform=`scale(${1.6-.3*p})`;rv(h,t);fade(tg,t,wt('waiting')-b0+.3,.25,14)}},true);
