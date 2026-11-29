import json,re
t=open('reel.tpl.html').read()
# look F Tokyo Neutral: off-black #111214, white, one soft coral #FF6B57; Inter 600/700 with generous spacing
t=t.replace("@font-face{font-family:IN;font-weight:500;","@font-face{font-family:IN;font-weight:600;src:url(../../engine/node_modules/@fontsource/inter/files/inter-latin-600-normal.woff2)}\n@font-face{font-family:IN;font-weight:700;src:url(../../engine/node_modules/@fontsource/inter/files/inter-latin-700-normal.woff2)}\n@font-face{font-family:IN;font-weight:500;")
for a,b in [('#0D0D0F','#111214'),('rgba(13,13,15','rgba(17,18,20'),('#E63B2E','#FF6B57'),('rgba(230,59,46','rgba(255,107,87'),('#FFD2CC','#FFD9D2'),('rgba(4,4,6,.38)','rgba(4,4,6,.26)')]:
    t=t.replace(a,b)
t=t.replace('.hl{background:#FF6B57;color:#fff;','.hl{background:#FF6B57;color:#111214;')
t=t.replace('.dg{background:#FF6B57;color:#fff;','.dg{background:#FF6B57;color:#111214;')
t=t.replace('.H{font:900 100px/1.0 IN;letter-spacing:-.02em;text-transform:uppercase}','.H{font:700 100px/1.08 IN;letter-spacing:-.025em}\n.HK{font:900 100px/1.0 IN;letter-spacing:-.035em;color:#fff;text-shadow:0 6px 34px rgba(0,0,0,.85),0 2px 6px rgba(0,0,0,.7)}\n.HK .hl{padding:0 .1em;border-radius:12px;text-shadow:none}')
t=t.replace('.K{font:500 24px/1.2 PM;letter-spacing:.24em;text-transform:uppercase}','.K{font:600 26px/1.2 IN;letter-spacing:.28em;text-transform:uppercase}')
a=t.index("const HOOKEV=");b=t.index("const scenes=SC.map")
head=t[:a];tail=t[b:]
sc=open('_scenes.js').read()
W=open('words.json').read().strip();B=json.load(open('beats.json'))['beats']
head=re.sub(r"const WS=.*?;\n","const WS="+W+";\n",head,count=1,flags=re.S)
head=re.sub(r"const BEATS=.*?;\n","const BEATS="+json.dumps(B)+";\n",head,count=1,flags=re.S)
SRC="The Tribune, Jagvir Goyal, 4 May 2019. Rules vary by city."
P={'ww':'Photo: Bibhu Behera / Unsplash.','h1':'Photo: Jasram Meena / Unsplash.','gt':'Photo: Vijay Kumar Gaba / Unsplash.','city':'Photo: Unsplash Momin / Unsplash.','ns':'Photo: Sanaila Rasheed / Unsplash.','bt':'Photo: Danish Puri / Unsplash.','bd':'Photo: Prateek Srivastava / Unsplash.'}
ILL="Illustration, not to scale. "
fine=("const FINE=[[0,'"+P['ww']+"'],[SC[1].t0,'"+P['ww']+"'],[SC[2].t0,'"+P['h1']+"'],[SC[3].t0,'"+P['gt']+"'],[SC[4].t0,'"+P['city']+"'],[SC[5].t0,'"+P['ns']+" "+SRC+"'],"
 "[SC[6].t0,'"+ILL+SRC+"'],[SC[7].t0,'"+P['bt']+" "+SRC+"'],[SC[8].t0,'"+ILL+SRC+"'],[SC[9].t0,'"+P['bd']+" "+SRC+"'],[SC[10].t0,'"+ILL+SRC+"'],[SC[11].t0,'"+P['ww']+" Education only, not advice.'],[SC[12].t0,'"+P['bt']+"'],[SC[13].t0,'"+P['ww']+"'],[END-1.8,'']];")
tail=re.sub(r"const AIL=.*?const FINE=\[.*?\];",lambda m:fine,tail,count=1,flags=re.S)
tail=tail.replace(" floors(t);\n","\n")
tail=re.sub(r"\[HOOKEV,wt\('thirty-four'\).*?\]\.forEach","[HOOKEV,wt('not'),wt('half'),wt('half',2),wt('waiting')].forEach",tail,count=1)
open('reel.html','w').write(head+sc+tail);print('ok')
