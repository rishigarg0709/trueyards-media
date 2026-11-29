import json,re
t=open('reel.tpl.html').read()
t=t.replace('.H{font:900 100px/1.0 IN;letter-spacing:-.02em;text-transform:uppercase}','.H{font:900 100px/1.0 IN;letter-spacing:-.02em;text-transform:uppercase}\n.HK{font:900 100px/1.0 IN;letter-spacing:-.035em;color:#fff;text-shadow:0 6px 34px rgba(0,0,0,.85),0 2px 6px rgba(0,0,0,.7)}\n.HK .hl{padding:0 .1em;border-radius:12px;text-shadow:none}')
t=t.replace("const END=WS[WS.length-1][2]+2.3;const OST=END;","const OST=WS[WS.length-1][2]+0.85;const END=OST+6.2;")
a=t.index("const HOOKEV=");b=t.index("const scenes=SC.map")
head=t[:a];tail=t[b:]
sc=open('_scenes.js').read()
o=open('_outro.part').read()
for x,y in [('#28c39d','#E63B2E'),('#0B1A15','#0D0D0F'),('rgba(11,26,21','rgba(13,13,15')]: o=o.replace(x,y)
W=open('words.json').read().strip();B=json.load(open('beats.json'))['beats']
head=re.sub(r"const WS=/\*WS\*/.*?;\n","const WS=/*WS*/"+W+";\n",head,count=1,flags=re.S)
head=re.sub(r"const BEATS=/\*BEATS\*/.*?;\n","const BEATS=/*BEATS*/"+json.dumps(B)+";\n",head,count=1,flags=re.S)
AIL="AI visualisation."
REAL="Delhi. Photo: Ravi Sharma / Unsplash."
fine=("const AIL='"+AIL+"';const REAL='"+REAL+"';const FINE=[[0,REAL],[SC[1].t0,AIL+' DDA PM-UDAY scheme page; PIB, 23 Oct 2019.'],[SC[2].t0,REAL+' About 40 lakh residents (DDA, PIB 2019).'],"
 "[SC[3].t0,AIL+' DDA PM-UDAY scheme page.'],[SC[4].t0,AIL+' DDA PM-UDAY scheme page.'],[SC[5].t0,AIL],[SC[6].t0,AIL+' Suraj Lamp case, 11 Oct 2011 (DDA page).'],"
 "[SC[7].t0,AIL+' NCT of Delhi (Recognition of Property Rights of Residents in Unauthorised Colonies) Act, 2019.'],[SC[8].t0,AIL+' Zeebiz; Devdiscourse, 7 Apr 2026: deeds or authorisation slips by 31 Mar 2026.'],"
 "[SC[9].t0,'Delhi residential building. Photo: Ravi Sharma / Unsplash. Devdiscourse, 7 Apr 2026; Zeebiz.'],[SC[10].t0,AIL+' Education only, not legal or property advice.'],[SC[11].t0,REAL],[OST,'']];")
tail=re.sub(r"const AIL=.*?const FINE=\[.*?\];",lambda m:fine,tail,count=1,flags=re.S)
tail=tail.replace(" floors(t);\n","\n")
tail=re.sub(r"\[HOOKEV,wt\('thirty-four'\).*?\]\.forEach","[HOOKEV,wt('gpa'),wt('2011'),wt('documents'),wt(\"'as-is\")].forEach",tail,count=1)
tail=tail.replace("const fo=cl((t-(END-1.75))/.2)*(1-cl((t-(END-.42))/.25));document.getElementById('fol').style.opacity=fo;scenes[scenes.length-1].sc.style.opacity=1-cl(fo*1.4);document.getElementById('brand').style.opacity=1-fo;",
 "document.getElementById('fol').style.opacity=0;document.getElementById('brand').style.opacity=t>=OST?1-cl((t-OST)/.3):1;")
open('reel.html','w').write(head+sc+o+tail);print('ok')
