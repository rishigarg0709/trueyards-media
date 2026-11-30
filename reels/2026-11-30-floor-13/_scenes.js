const HOOKEV=wt('14');
// ================= SCENES (look T TrueYards Brand: teal #28c39d, deep green #0E6B50, white, ink #0F1A17; Inter 800/900, Plex Mono kickers) =================
const BG='#0F1A17';(()=>{const st=document.createElement('style');st.textContent='.pbx>*{position:absolute}';document.head.appendChild(st)})();const KC='#FFFFFF';const TE='#28c39d';
const num=(p,css)=>mk(p,'N ts',css+';opacity:0','');
const cnt=(e,t,a,du,f)=>{e.style.opacity=cl((t-a+.1)/.15);const p=eo((t-a)/du);e.innerHTML=f(p);return p};
// pb: a 3072x5504 (4K) image placed so 4K point (cx,cy) sits at layout (ox,oy) at k layout px per 4K px; children use 4K coords via b.P
const pb=(p,src,k,cx,cy,ox,oy,fx,fy)=>{const W=3072*k,H=5504*k;const b=mk(p,'pbx',`left:${ox-cx*k}px;top:${oy-cy*k}px;width:${W}px;height:${H}px;transform-origin:${(fx??cx)*k}px ${(fy??cy)*k}px`);
 const i=document.createElement('img');i.src='img/'+src+'.jpg';i.style.cssText=`position:absolute;left:0;top:0;width:${W}px;height:${H}px`;b.appendChild(i);b.im=i;b.k=k;return b};
// lift buttons (4K coords): 10 rows, two columns; numbers skip 4 and 13
const RY=[2084,2240,2400,2556,2716,2876,3032,3190,3346,3504],CX=[1390,1680];
const NUMS=[['20','21'],['18','19'],['16','17'],['14','15'],['11','12'],['9','10'],['7','8'],['5','6'],['2','3'],['G','1']];
const panel=(b,lit)=>{const k=b.k;const E={};NUMS.forEach((r,ri)=>r.forEach((n,ci)=>{const x=CX[ci]*k,y=RY[ri]*k,d=128*k;
  const g=mk(b,'',`left:${x-d/2}px;top:${y-d/2}px;width:${d}px;height:${d}px;border-radius:50%;opacity:0;box-shadow:0 0 ${18*k/.6}px ${6*k/.6}px rgba(40,195,157,.95),inset 0 0 ${10*k/.6}px rgba(40,195,157,.9);border:${5*k/.6}px solid ${TE}`);
  const e=mk(b,'',`left:${x-60}px;top:${y-(30*k/.6)}px;width:120px;text-align:center;font:800 ${46*k/.6}px/${60*k/.6}px IN;color:rgba(15,26,23,.62);text-shadow:0 1px 0 rgba(255,255,255,.7)`,n);
  E[n]={g,e}}));return E};
const lite=(o,t,a)=>{const p=cl((t-a)/.12);o.g.style.opacity=p;o.e.style.color=p>.5?'#0E6B50':'rgba(15,26,23,.62)';o.g.style.transform=`scale(${1+.25*(1-eo((t-a)/.3))})`};
// 1. HOOK: bright lift panel, numbers jump 12 to 14, BIG hook text on screen at frame 0 (D73)
add(0,sc=>{const b=pb(sc,'l1',.6,1535,2084,540,800,1535,2636);b.im.style.filter='brightness(1.04) saturate(1.05)';const E=panel(b);
 mk(sc,'sh','background:linear-gradient(180deg,rgba(15,26,23,.7) 0%,rgba(15,26,23,.55) 20%,rgba(15,26,23,.18) 34%,rgba(15,26,23,0) 40%)');
 const h=mk(sc,'HK ts','left:64px;top:250px;width:980px','<div style="font-size:200px;line-height:1.0;white-space:nowrap">12... 14.</div><div style="font-size:88px;line-height:1.1;margin-top:22px;white-space:nowrap">Where is <span class="hl">FLOOR 13?</span></div>');
 return t=>{const p=eio(t/3.6);b.style.transform=`scale(${1+.16*p})`;const q=eo(t/.16);h.style.transform=`scale(${1.06-.06*q})`;h.style.transformOrigin='0 50%';
  lite(E['12'],t,wt('12'));lite(E['14'],t,wt('14'));b.style.marginLeft=shake(t,HOOKEV,6)+'px'}});
// 2. Real tower, tilt up while a floor counter skips 13. "Gayab? Nahi."
add(wt('gayab')-.1,sc=>{const b=box(sc,'rA',540,960,'50% 100%');b.im.style.filter='brightness(1.06) saturate(1.06)';mk(sc,'sh','background:'+GB(34));
 const b0=wt('gayab')-.1;
 const fc=mk(sc,'',`left:72px;top:1060px;font:500 26px/1 PM;letter-spacing:.2em;color:#fff;opacity:0`,'');
 const h=mk(sc,'H ts','left:68px;top:1110px;font-size:190px;opacity:0','GONE?');
 const n=mk(sc,'H ts','left:70px;top:1300px;font-size:120px;opacity:0','<span class="hl">NO.</span>');
 return t=>{b.style.transform='scale(1.06)';b.im.style.objectPosition=`50% ${100-70*eio(t/1.1)}%`;const f=[10,11,12,14][Math.min(3,Math.floor(t/.22))];fc.style.opacity=cl(t/.1);fc.innerHTML='● FLOOR <span style="color:'+TE+';font-size:34px">'+f+'</span>';
  slam(h,t,.06,1.5,0);const a=wt('nahi')-b0;if(t>=a){slam(n,t,a,1.8,-3);h.style.opacity=.45}else n.style.opacity=0}},true);
// 3. Hero: real-looking tower with one teal floor (AI). "Floor wahi hai, bas uska number badal diya"
add(wt('floor',2)-.1,sc=>{const b=pb(sc,'t2',.3516,1536,2752,540,960,1539,2930);b.im.style.filter='brightness(1.05) saturate(1.05)';mk(sc,'sh','background:'+GB(42));
 const b0=wt('floor',2)-.1;const k=.3516;
 const tg=mk(b,'tag',`left:${2340*k+14}px;top:${2930*k-24}px;opacity:0`,'<span class="n13">13</span>');
 const h=T(sc,'H ts','left:70px;top:1190px;width:960px;font-size:118px',[['Same',wt('wahi')],['floor.',wt('hai')],['\n'],['New',wt('number'),'hl',1],['number.',wt('number'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1+.16*eio(t/2.6)})`;const a=wt('number')-b0;tg.style.opacity=cl((t-.3)/.2);tg.firstChild.textContent=t>=a?'14':'13';tg.style.transform=t>=a?`scale(${1+.3*(1-eo((t-a)/.25))})`:'none';rv(h,t)}},true);
// 4a. Sales table (AI): Anarock to Business Standard, developers...
add(wt('anarock')-.1,sc=>{const b=box(sc,'s3',560,820,'50% 50%');b.im.style.filter='brightness(1.06) saturate(1.04)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const k=T(sc,'K ts','left:72px;top:1120px;color:'+KC,[['●',wt('anarock'),'c'],['Anarock',wt('anarock')],['to',wt('business')],['Business',wt('business')],['Standard',wt('standard')]]);
 const h=T(sc,'M ts','left:70px;top:1170px;width:960px;font-size:92px',[['Developers',wt('developers')],['\n'],['skip',wt('4'),'',1],['floors',wt('4')]]);
 return t=>{b.style.transform=`scale(${1.04+.12*eio(t/3.4)}) rotate(${-1*eio(t/3.4)}deg)`;rv(k,t);rv(h,t)}},true);
// 4b. Keys with blank tags (AI crop): skipped 4 and 13
add(wt('4')-.08,sc=>{const b=box(sc,'s3',520,1140,'50% 50%');b.im.style.filter='brightness(1.08) saturate(1.04)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const b0=wt('4')-.08;
 const k=mk(sc,'K ts','left:72px;top:1120px;color:'+KC+';opacity:0','● Skipped');
 const n4=mk(sc,'H ts','left:66px;top:1160px;font-size:230px;opacity:0','<span style="text-decoration:line-through;text-decoration-color:'+TE+';text-decoration-thickness:18px">4</span>');
 const n13=mk(sc,'H ts','left:330px;top:1160px;font-size:230px;opacity:0','<span style="text-decoration:line-through;text-decoration-color:'+TE+';text-decoration-thickness:18px">13</span>');
 return t=>{b.style.transform=`scale(${1.7+.12*eio(t/2.2)}) translateX(${-14*eio(t/2.2)}px)`;fade(k,t,.02,.2,10);slam(n4,t,.08,1.7,0);const a=wt('13',2)-b0;if(t>=a)slam(n13,t,a,1.7,0);else n13.style.opacity=0}},false);
// 4c. Back in the lift (AI): 8, 11 and 17 light up teal, the lucky numbers that sell
add(wt('8')-.1,sc=>{const b=pb(sc,'l1',.52,1535,2800,540,860,1535,2800);b.im.style.filter='brightness(1.05)';const E=panel(b);mk(sc,'sh','background:'+GB(58));
 const k=T(sc,'K ts','left:72px;top:1230px;color:'+KC,[['●',wt('lucky'),'c'],['Lucky',wt('lucky')],['numbers',wt('numbers')],['sell',wt('bechte')]]);
 const h=T(sc,'H ts','left:70px;top:1280px;width:960px;font-size:130px',[['8,',wt('8'),'',1],['11,',wt('11'),'',1],['17',wt('17'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.12-.1*eio(t/2.6)})`;lite(E['8'],window.GT,wt('8'));lite(E['11'],window.GT,wt('11'));lite(E['17'],window.GT,wt('17'));rv(k,t);rv(h,t)}},true);
// 5a. Real towers (photo): over half of luxury buyers, Tier-1 cities
add(wt('kyun')-.1,sc=>{const b=box(sc,'rB',540,900,'50% 40%');b.im.style.filter='brightness(1.1) saturate(1.06)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(44));
 const b0=wt('kyun')-.1;
 const q=mk(sc,'H ts','left:68px;top:1020px;font-size:120px;opacity:0','WHY?');
 const n=num(sc,'left:56px;top:1080px;color:#fff;font-size:240px;font-weight:200');
 const u=T(sc,'M ts','left:72px;top:1330px;width:960px;font-size:70px',[['of',wt('luxury')],['luxury',wt('luxury'),'hl'],['buyers',wt('buyers')]]);
 const s=T(sc,'K ts','left:72px;top:1040px;color:'+KC,[['●',wt('tier-1'),'c'],['Tier-1',wt('tier-1')],['cities',wt('cities')]]);
 return t=>{b.style.transform=`scale(${1.1+.1*eio(t/3)}) translateY(${30*eio(t/3)}px)`;slam(q,t,.05,1.5,0);const a=wt('aadhe')-b0;if(t>=wt('tier-1')-b0-.1)q.style.opacity=0;cnt(n,t,a-.05,.5,p=>Math.round(50*p)+'%+');rv(u,t);rv(s,t)}},true);
// 5b. Brass vastu compass (AI crop): check numerology or vastu
add(wt('numerology')-.1,sc=>{const b=box(sc,'s3',380,700,'50% 50%');b.im.style.filter='brightness(1.1) saturate(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const k=mk(sc,'K ts','left:72px;top:1120px;color:'+KC+';opacity:0','● Before they buy');
 const h=T(sc,'H ts','left:70px;top:1170px;width:960px;font-size:108px',[['Numerology',wt('numerology')],['\n'],['or',wt('ya')],['vastu',wt('vastu'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.9+.18*eio(t/2.2)}) rotate(${2*eio(t/2.2)}deg)`;fade(k,t,.05,.2,10);rv(h,t)}},false);
// 6. Section model (AI): the floor labelled 14 is really the 13th (tell-a-friend beat)
add(wt('matlab')-.1,sc=>{const b=pb(sc,'m4',.42,1560,2300,540,880,1560,2300);b.im.style.filter='brightness(1.06) saturate(1.02)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(58));
 const b0=wt('matlab')-.1;const k=.42;
 const L=[];for(let i=0;i<5;i++){const y=(2300+(2-i)*150)*k;L.push(mk(b,'',`left:${1100*k-300}px;width:300px;justify-content:flex-end;top:${y-22}px;height:44px;white-space:nowrap;opacity:0;display:flex;align-items:center;gap:12px;font:500 30px/1 PM;letter-spacing:.1em;color:#0F1A17`,
  `<span class="lb" style="background:#fff;padding:6px 12px;border-radius:6px;box-shadow:0 4px 14px rgba(0,0,0,.25)">${['11','12','14','15','16'][i]}</span><span style="width:46px;height:3px;background:#0F1A17;display:inline-block"></span>`))}
 const lb=L[2].querySelector('.lb');
 const k1=T(sc,'K ts','left:72px;top:1250px;color:'+KC,[['●',wt('aapka'),'c'],['Your',wt('aapka')],['14th',wt('14th')],['floor',wt('floor',3)]]);
 const h=T(sc,'H ts','left:70px;top:1300px;width:960px;font-size:112px',[['is',wt('asal')],['the',wt('asal')],['real',wt('asal')],['13th',wt('13th'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1+.2*eio(t/3.4)})`;L.forEach((e,i)=>fade(e,t,.15+i*.06,.2,0));const a=wt('13th')-b0;
  if(t>=a){lb.innerHTML='<s style="opacity:.55">14</s> <span style="color:#28c39d">13</span>';lb.style.background='#0F1A17';lb.style.color='#fff';lb.style.transformOrigin='100% 50%';lb.style.transform=`scale(${1.35-.15*eo((t-a)/.25)})`}else{lb.textContent='14';lb.style.background='#fff';lb.style.color='#0F1A17';lb.style.transform=t>=wt('14th')-b0?'scale(1.3)':'none'}
  rv(k1,t);rv(h,t);b.style.marginLeft=shake(t,a,5)+'px'}},true);
// 7. Fire stair landing (AI): the blank board gets its floor number. NBC 2016 Part 4
add(wt('par')-.1,sc=>{const b=pb(sc,'f5',.42,1295,2185,540,760,1295,2185);b.im.style.filter='brightness(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const b0=wt('par')-.1;const k=.42;
 const bd=mk(b,'',`left:${1000*k}px;top:${1990*k}px;width:${590*k}px;height:${390*k}px;display:flex;flex-direction:column;align-items:center;justify-content:center;opacity:0;color:#0F1A17`,
  `<div style="font:500 ${54*k/.42*.5}px/1 PM;letter-spacing:.2em">FLOOR</div><div style="font:900 ${230*k}px/1 IN;letter-spacing:-.04em">14</div>`);
 const k1=T(sc,'K ts','left:72px;top:1150px;color:'+KC,[['●',wt('fire'),'c'],['Fire',wt('fire')],['code',wt('code')]]);
 const h=T(sc,'M ts','left:70px;top:1200px;width:960px;font-size:84px',[['Every',wt('har')],['landing',wt('landing'),'hl'],['\n'],['shows',wt('floor',4)],['its',wt('floor',4)],['floor',wt('number',2)],['number',wt('number',2)]]);
 return t=>{b.style.transform=`scale(${1+.32*eio(t/3.6)})`;const a=wt('landing')-b0;bd.style.opacity=cl((t-a)/.12);bd.style.transform=`scale(${1+.2*(1-eo((t-a)/.25))})`;rv(k1,t);rv(h,t)}},true);
// 8a. The teal tower again, pan down to the entrance: Vancouver ended skipping
add(wt('vancouver')-.1,sc=>{const b=box(sc,'t2',540,1500,'50% 100%');b.im.style.filter='brightness(1.06) saturate(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(40));
 const k1=T(sc,'K ts','left:72px;top:1040px;color:'+KC,[['●',wt('vancouver'),'c'],['Vancouver,',wt('vancouver')],['Canada',wt('vancouver')]]);
 const h=T(sc,'H ts','left:70px;top:1090px;width:960px;font-size:116px',[['No',wt('skipping')],['more',wt('skipping')],['\n'],['skipping',wt('band'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1.5-.1*eio(t/2.6)})`;b.im.style.objectPosition=`50% ${35+40*eio(t/2.6)}%`;rv(k1,t);rv(h,t)}},true);
// 8b. Stair handrail pan up (AI crop): firefighters got confused
add(wt('firefighters')-.1,sc=>{const b=box(sc,'f5',820,980,'50% 50%');b.im.style.filter='brightness(1.06) saturate(1.05)';mk(sc,'sh','background:'+GTOP+')');mk(sc,'sh','background:'+GB(42));
 const h=T(sc,'H ts','left:70px;top:1180px;width:960px;font-size:106px',[['Firefighters',wt('firefighters')],['\n'],['got',wt('confuse')],['confused',wt('confuse'),'hl',1]]);
 return t=>{b.style.transform=`scale(1.75) translateY(${50-90*eio(t/1.6)}px)`;rv(h,t)}},false);
// 9. Lift close-up, 14 lit (AI crop): fear of 13, or a bargain?
add(wt('toh',2)-.1,sc=>{const b=pb(sc,'l1',.72,1535,2556,870,640,1390,2556);b.im.style.filter='brightness(1.05)';const E=panel(b);mk(sc,'sh','background:'+GB(42));
 const b0=wt('toh',2)-.1;
 const k1=T(sc,'K ts','left:72px;top:1150px;color:'+KC,[['●',wt('ghar'),'c'],['The',wt('ghar')],['family',wt('ghar')],['debate',wt('bahas')]]);
 const h=T(sc,'H ts','left:70px;top:1200px;width:960px;font-size:110px',[['Fear',wt('13',3)],['of',wt('se',2)],['13...',wt('darr')],['\n'],['or',wt('ya',2)],['a',wt('sasta')],['bargain?',wt('deal'),'hl',1]]);
 return t=>{b.style.transform=`scale(${1+.08*eio(t/3)})`;E['14'].g.style.opacity=1;E['14'].e.style.color='#0E6B50';rv(k1,t);rv(h,t)}},true);
// 10. Send card over the teal tower, blurred
add(wt('send')-.1,sc=>{const b=box(sc,'t2',540,1000,'50% 50%');b.im.style.filter='brightness(.98) saturate(1.04) blur(3px)';mk(sc,'sh','background:linear-gradient(180deg,rgba(15,26,23,.45),rgba(15,26,23,.62))');
 const c=mk(sc,'',`left:90px;width:900px;top:520px;background:#fff;border-radius:40px;padding:54px 56px 50px;box-shadow:0 40px 90px rgba(0,0,0,.45);opacity:0;color:#0F1A17;font-family:IN`,
  `<div style="font:500 26px/1 PM;letter-spacing:.2em;color:#0E6B50;text-transform:uppercase">● Send this to</div><div style="font:800 74px/1.1 IN;letter-spacing:-.03em;margin-top:26px">the uncle who'd<br>never buy on<br><span class="hl">floor 13</span></div>`);
 return t=>{b.style.transform=`scale(${1.12-.08*eio(t/3)})`;const p=eb(cl((t-.05)/.5));c.style.opacity=cl((t-.05)/.2);c.style.transform=`translateY(${(1-p)*120}px) scale(${.95+.05*p})`}},false);
