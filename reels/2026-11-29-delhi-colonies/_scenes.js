const HOOKEV=wt('zaroori');
// ================= SCENES (look A Newsroom Red: near-black #0D0D0F, white, one red #E63B2E; Inter 900 caps, Plex Mono kickers, thin red document brackets) =================
const BG='#0D0D0F';const KC='#FFFFFF';
const num=(p,css)=>mk(p,'N ts',css+';opacity:0','');
const cnt=(e,t,a,du,f)=>{e.style.opacity=cl((t-a+.1)/.15);const p=eo((t-a)/du);e.innerHTML=f(p);return p};
const fmt=n=>n.toLocaleString('en-IN');
const street=(sc,ox,oy,pos)=>box(sc,'h1',ox||540,oy||1100,pos||'50% 100%');
// 1. HOOK: bright real Delhi street, houses wall to wall, push-in from frame 0; BIG hook text on screen at frame 0 (D73); line spoken from 0 s
add(0,sc=>{const b=street(sc,540,1300,'50% 78%');b.im.style.filter='brightness(1.12) saturate(1.08) contrast(1.03)';
 mk(sc,'sh','background:linear-gradient(180deg,rgba(13,13,15,.62) 0%,rgba(13,13,15,.42) 22%,rgba(13,13,15,.12) 36%,rgba(13,13,15,0) 44%)');
 const h=mk(sc,'HK ts','left:64px;top:262px;width:960px','<div style="font-size:84px;line-height:1.04;white-space:nowrap">Why were lakhs of</div><div style="font-size:84px;line-height:1.04;white-space:nowrap">Delhi homes</div><div style="font-size:200px;line-height:1.0;margin-top:18px"><span class="hl">NEVER</span></div><div style="font-size:128px;line-height:1.0;margin-top:14px;white-space:nowrap">registered?</div>');
 const t1=wt('delhi',2)-.15;
 return t=>{const p=eio(t/3.4);b.style.transform=`scale(${1.04+.1*p}) translateY(${-40*p}px)`;const q=eo(t/.16);h.style.transform=`scale(${1.06-.06*q})`;h.style.transformOrigin='0 50%';h.style.opacity=1-cl((t-t1)/.15);b.style.marginLeft=shake(t,HOOKEV,6)+'px'}});
// 2. Master plan on a drafting table (AI): 1,731 colonies that grew without an approved plan
add(wt('delhi',2)-.1,sc=>{const b=box(sc,'plan',540,800,'50% 45%');b.im.style.filter='brightness(1.08) saturate(1.02)';mk(sc,'sh','background:'+GB(50));
 const b0=wt('delhi',2)-.1;
 const k=T(sc,'K ts','left:72px;top:1070px;color:'+KC,[['●',wt('delhi',2),'c'],['Delhi',wt('delhi',2)],['·',wt('mein',2)],['PM-UDAY',wt('mein',2)],['list',wt('mein',2)]]);
 const n=num(sc,'left:56px;top:1110px;color:#fff;font-size:250px');
 const u=T(sc,'M ts','left:72px;top:1370px;width:960px',[['colonies',wt('colonies'),'hl'],['built',wt('bina')],['with',wt('bina')],['no',wt('bina')],['approved',wt('approved')],['plan',wt('plan')]]);
 return t=>{b.style.transform=`scale(${1.05+.14*eio(t/4.2)}) rotate(${-1.2*eio(t/4.2)}deg)`;rv(k,t);cnt(n,t,.2,wt('colonies')-b0-.1,p=>fmt(Math.round(1731*p)));rv(u,t)}},true);
// 3. Back to the real street, lower crop, pan: about 40 lakh people
add(wt('inmein')-.1,sc=>{const b=street(sc,300,1500,'20% 100%');b.im.style.filter='brightness(1.1) saturate(1.06)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(46));
 const b0=wt('inmein')-.1;
 const k=mk(sc,'K ts','left:72px;top:1080px;color:'+KC+';opacity:0','● Living in these colonies');
 const h=T(sc,'H ts','left:70px;top:1130px;width:960px;font-size:150px',[['~40',wt('40'),'',1],['lakh',wt('lakh'),'hl',1]]);
 const s=T(sc,'B ts','left:72px;top:1310px;width:900px',[['people',wt('log')]]);
 return t=>{b.style.transform=`scale(1.42) translateX(${120-200*eio(t/3.2)}px)`;fade(k,t,.15,.25,10);rv(h,t);rv(s,t)}},true);
// 4. The papers (AI): sale paper being stamped. "Yahan ghar bikte the GPA..."
add(wt('yahan')-.1,sc=>{const b=box(sc,'deed',640,1000,'60% 55%');b.im.style.filter='brightness(1.06) saturate(1.02) contrast(1.04)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const b0=wt('yahan')-.1;
 const k=T(sc,'K ts','left:72px;top:1140px;color:'+KC,[['●',wt('yahan'),'c'],['Homes',wt('ghar',2)],['changed',wt('bikte')],['hands',wt('bikte')],['on',wt('the',1)]]);
 const L=[['GPA.','gpa'],['Will.','will'],['Agreement to sell.','agreement']].map((r,i)=>[mk(sc,'H ts',`left:70px;top:${1190+i*118}px;width:980px;font-size:${i==2?92:116}px;opacity:0`,r[0]),r[1]]);
 return t=>{b.style.transform=`scale(${1.3-.16*eio(t/3.4)})`;rv(k,t);L.forEach(([e,wd])=>{const a=wt(wd)-b0-.05;if(t>=a)slam(e,t,a,1.5,0);else e.style.opacity=0})}},true);
// 5. Folder of papers tied with tape (AI), push on the rubber stamp; registry office line starts
add(wt('registry')-.1,sc=>{const b=box(sc,'file',360,1100,'40% 60%');b.im.style.filter='brightness(1.05) saturate(1.0) contrast(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(52));
 const k=T(sc,'K ts','left:72px;top:1150px;color:'+KC,[['●',wt('registry'),'c'],['At',wt('registry')],['the',wt('registry')],['registry',wt('registry')],['office',wt('office')]]);
 const h=T(sc,'M ts','left:70px;top:1200px;width:960px;font-size:84px',[['these',wt('yeh')],['papers',wt('kaagaz',2)],['\n'],['could',wt('register')],['not',wt('nahi',2),'hl',1],['be',wt('hote')],['registered',wt('hote')]]);
 return t=>{b.style.transform=`scale(${1.5+.14*eio(t/2.6)}) translate(${30*eio(t/2.6)}px,${-20*eio(t/2.6)}px)`;rv(k,t);rv(h,t)}},false);
// 6. Sub-registrar counter (AI), red document brackets close in, NOT REGISTERED stamp
add(wt('nahi',2)+.25,sc=>{const b=box(sc,'reg',540,900,'50% 40%');b.im.style.filter='brightness(1.12) saturate(1.0) contrast(1.04)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(56));
 const b0=wt('nahi',2)+.25;const br=corners(sc,150,560,930,1160,60,6);
 const st=mk(sc,'stamp','left:120px;top:1240px;opacity:0;font-size:92px','NOT REGISTERED');
 return t=>{b.style.transform=`scale(${1.12-.08*eio(t/2.2)})`;crn(br,t,.05);if(t>=.12)slam(st,t,.12,1.8,-4);else st.style.opacity=0;b.style.marginLeft=shake(t,.12,6)+'px'}},true);
// 7. 2011: brass stamp over blank paper (AI); Supreme Court: GPA is not a sale
add(wt('2011')-.1,sc=>{const b=box(sc,'stamp',540,800,'50% 50%');b.im.style.filter='brightness(1.18) saturate(1.0) contrast(1.02)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(54));
 const b0=wt('2011')-.1;
 const yv=mk(sc,'Y ts','left:64px;top:1060px;opacity:0;font-size:190px','2011');
 const k=T(sc,'K ts','left:72px;top:1270px;color:'+KC,[['●',wt('supreme'),'c'],['Supreme',wt('supreme')],['Court',wt('court')]]);
 const h=T(sc,'H ts','left:70px;top:1320px;width:960px;font-size:100px',[['GPA',wt('gpa',2)],['is',wt('property')],['not',wt('transfer')],['a',wt('transfer')],['sale',wt('nahi',3),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.08+.1*eio(t/3.6)}) translateY(${-24*eio(t/3.6)}px)`;fade(yv,t,.05,.25,20);rv(k,t);rv(h,t)}},true);
// 8. 2019 law (AI): keys on a folded deed; ownership through a conveyance deed
add(wt('phir')-.1,sc=>{const b=box(sc,'keys',330,1560,'18% 50%');b.im.style.filter='brightness(1.22) saturate(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(56));
 const b0=wt('phir')-.1;
 const yv=mk(sc,'Y ts','left:64px;top:1060px;opacity:0;font-size:190px','2019');
 const k=T(sc,'K ts','left:72px;top:1270px;color:'+KC,[['●',wt('naya'),'c'],['New',wt('naya')],['law',wt('law')]]);
 const h=T(sc,'M ts','left:70px;top:1320px;width:960px;font-size:84px',[['Ownership',wt('ownership')],['via',wt('milegi')],['\n'],['conveyance',wt('conveyance'),'hl'],['deed',wt('deed'),'hl']]);
 return t=>{b.style.transform=`translateY(-640px) scale(${1.45+.12*eio(t/3.6)})`;fade(yv,t,wt('2019')-b0-.15,.25,20);rv(k,t);rv(h,t)}},true);
// 9. Tell-a-friend beat: records room full of files (AI); 40 lakh people, about 40,000 papers
add(wt('par',2)-.1,sc=>{const b=box(sc,'recs',540,700,'50% 35%');b.im.style.filter='brightness(1.1) saturate(1.02) contrast(1.03)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(38));
 const b0=wt('par',2)-.1;
 const k=T(sc,'K ts','left:72px;top:1030px;color:'+KC,[['●',wt('march'),'c'],['By',wt('march')],['March',wt('march')],['2026',wt('tak')]]);
 const a=T(sc,'M ts','left:70px;top:1080px;width:960px;font-size:72px',[['40',wt('march')],['lakh',wt('march')],['people.',wt('tak')]]);
 const n=num(sc,'left:56px;top:1170px;color:#fff;font-size:230px');
 const u=T(sc,'M ts','left:72px;top:1420px;width:960px',[['papers',wt('documents'),'hl'],['issued',wt('bane')]]);
 return t=>{b.style.transform=`scale(${1.04+.18*eio(t/4)})`;rv(k,t);rv(a,t);rv(u,t);const a0=wt('sirf')-b0;cnt(n,t,a0,wt('documents')-wt('sirf')+.1,p=>'~'+fmt(Math.round(40000*p/100)*100));if(t>=wt('bane')-b0+.25)b.style.marginLeft=shake(t,wt('bane')-b0+.25,5)+'px'}},true);
// 10. April 2026: real Delhi residential building (photo), tilt up; 1,511 colonies, as-is
add(wt('april')-.1,sc=>{const b=box(sc,'dbld',540,900,'50% 100%');b.im.style.filter='brightness(1.08) saturate(1.06)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(36));
 const b0=wt('april')-.1;
 const k=T(sc,'K ts','left:72px;top:1060px;color:'+KC,[['●',wt('april'),'c'],['April',wt('april')],['2026',wt('2026',2)]]);
 const n=num(sc,'left:56px;top:1100px;color:#fff;font-size:230px;font-weight:200');
 const u=T(sc,'M ts','left:72px;top:1340px;width:960px',[['colonies',wt('colonies',2)],['cleared',wt('regularise')]]);
 const st=mk(sc,'stamp','left:72px;top:1440px;opacity:0;font-size:80px','AS-IS');
 return t=>{b.style.transform='scale(1.08)';b.im.style.objectPosition=`50% ${100-55*eio(t/4)}%`;cnt(n,t,wt('1511')-b0-.1,.6,p=>fmt(Math.round(1511*p)));rv(k,t);rv(u,t);const ta=wt("'as-is")-b0;if(t>=ta)slam(st,t,ta,1.8,-6);else st.style.opacity=0}},true);
// 11. Which paper is it? magnifier on a printed deed (AI)
add(wt('toh',2)-.1,sc=>{const b=box(sc,'mag',600,900,'55% 55%');b.im.style.filter='brightness(1.06) saturate(1.02) contrast(1.04)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(52));
 const k=T(sc,'K ts','left:72px;top:1120px;color:'+KC,[['●',wt('agli'),'c'],['Seeing',wt('dekho')],['a',wt('dekho')],['home',wt('ghar',3)],['in',wt('ghar',3)],['Delhi?',wt('dekho')]]);
 const h=T(sc,'H ts','left:70px;top:1170px;width:960px;font-size:128px',[['Which',wt('poochho')],['\n'],['paper',wt('kaunsa'),'hl',1],['\n'],['is',wt('hai',2)],['it?',wt('hai',2)]]);
 return t=>{b.style.transform=`scale(${1.12+.2*eio(t/3.4)})`;rv(k,t);rv(h,t)}},true);
// 12. Send card over the frame-0 street, blurred (loops back to the hook picture)
add(wt('send')-.1,sc=>{const b=street(sc,540,1100,'50% 78%');b.im.style.filter='brightness(.95) saturate(1.04) blur(3px)';mk(sc,'sh','background:linear-gradient(180deg,rgba(13,13,15,.5),rgba(13,13,15,.7))');
 const c=mk(sc,'',`left:90px;width:900px;top:560px;background:#fff;border-radius:40px;padding:54px 56px 50px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0;color:#0D0D0F;font-family:IN`,
  `<div style="font:500 26px/1 PM;letter-spacing:.2em;color:#E63B2E;text-transform:uppercase">● Send this to</div><div style="font:800 76px/1.08 IN;letter-spacing:-.03em;margin-top:26px">anyone whose<br>family home<br>is on <span class="hl">GPA</span></div>`);
 const ar=svg(sc,'opacity:0','<path d="M780 1120 L900 1120 M860 1080 L900 1120 L860 1160" stroke="#E63B2E" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>');
 return t=>{b.style.transform=`scale(${1.14-.08*eio(t/3)})`;const p=eb(cl((t-.05)/.5));c.style.opacity=cl((t-.05)/.2);c.style.transform=`translateY(${(1-p)*120}px) scale(${.95+.05*p})`;ar.style.opacity=cl((t-.5)/.2);ar.style.transform=`translateX(${8*Math.sin(t*6)}px)`}},false);
