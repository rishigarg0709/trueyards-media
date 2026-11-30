import json,re
t=open('reel.tpl.html').read()
# look T: teal #28c39d accent, ink #0F1A17
for x,y in [('#E63B2E','#28c39d'),('rgba(230,59,46','rgba(40,195,157'),('#0D0D0F','#0F1A17'),('rgba(13,13,15','rgba(15,26,23'),('#FFF4F2','#F2FFFB'),('#FFD2CC','#BFF3E4')]: t=t.replace(x,y)
t=t.replace('.hl{background:#28c39d;color:#fff;','.hl{background:#28c39d;color:#0F1A17;')
t=t.replace('.dg{background:#28c39d;color:#fff;','.dg{background:#28c39d;color:#0F1A17;')
t=t.replace('.H{font:900 100px/1.0 IN;letter-spacing:-.02em;text-transform:uppercase}','.H{font:900 100px/1.0 IN;letter-spacing:-.02em;text-transform:uppercase}\n.HK{font:900 100px/1.0 IN;letter-spacing:-.035em;color:#fff;text-shadow:0 6px 34px rgba(0,0,0,.85),0 2px 6px rgba(0,0,0,.7)}\n.HK .hl{padding:0 .1em;border-radius:12px;text-shadow:none}')
t=t.replace("const END=WS[WS.length-1][2]+2.3;const OST=END;","const OST=WS[WS.length-1][2]+0.85;const END=OST+6.2;")
a=t.index("const HOOKEV=");b=t.index("const scenes=SC.map")
head=t[:a];tail=t[b:]
sc=open('_scenes.js').read()
o=open('_outro.part').read().replace('img/h1.jpg','img/t2.jpg')
W=open('words.json').read().strip();B=json.load(open('beats.json'))['beats']
head=re.sub(r"const WS=/\*WS\*/.*?;\n","const WS=/*WS*/"+W+";\n",head,count=1,flags=re.S)
head=re.sub(r"const BEATS=/\*BEATS\*/.*?;\n","const BEATS=/*BEATS*/"+json.dumps(B)+";\n",head,count=1,flags=re.S)
AIL="AI visualisation."
BS="Anarock, Business Standard, 26 Oct 2025."
A="AI visualisation."
BS="Anarock, Business Standard, 26 Oct 2025."
F=[(0,A),(1,"Photo: Vaibhav Surana / Unsplash."),(2,A),(3,A+" "+BS),(4,A+" "+BS),(5,A+" "+BS),(6,"Photo: Prathamesh Andhale / Unsplash. "+BS+" Luxury buyers, Tier-1 cities."),(7,A+" "+BS),(8,A),(9,A+" National Building Code 2016, Part 4."),(10,A+" Daily Hive, 13 Dec 2024."),(11,A+" Daily Hive, 13 Dec 2024."),(12,A+" No reliable data on any discount. Educational content, not advice."),(13,A)]
fine="const AIL='"+A+"';const FINE=["+",".join("[SC[%d].t0,'%s']"%(i,x.replace("'","\\'")) for i,x in F)+",[OST,'']];"
tail=re.sub(r"const AIL=.*?const FINE=\[.*?\];",lambda m:fine,tail,count=1,flags=re.S)
tail=tail.replace(" floors(t);\n","\n")
tail=re.sub(r"\[HOOKEV,wt\('thirty-four'\).*?\]\.forEach","[HOOKEV,wt('4'),wt('13th'),wt('landing'),wt('band')].forEach",tail,count=1)
tail=tail.replace("const fo=cl((t-(END-1.75))/.2)*(1-cl((t-(END-.42))/.25));document.getElementById('fol').style.opacity=fo;scenes[scenes.length-1].sc.style.opacity=1-cl(fo*1.4);document.getElementById('brand').style.opacity=1-fo;",
 "document.getElementById('fol').style.opacity=0;document.getElementById('brand').style.opacity=t>=OST?1-cl((t-OST)/.3):1;")
open('reel.html','w').write(head+sc+o+tail);print('ok')
