import json
SL="2026-12-18-scam-alert-2"; RAW=f"https://raw.githubusercontent.com/rishigarg0709/trueyards-media/main/drafts/{SL}/"
SRC="Sources: Patna High Court judgment, 26 Nov 2026 (Law Chakra, AIR News); RERA Act 2016 s.11, s.13. Footage: Pixabay."
GEN="General information, not legal advice. Rules vary by state."
ig=f"""Scam Alert #2: ₹42 lakh diye. Flat mein pehle se doosri family.

Patna, 2012: registry hui, home loan chala, par builder wahi flat 2011 mein kisi aur ko bech chuka tha.
Patna High Court, 26 Nov 2026: ek flat do logon ko dena deficiency in service, aur usse chhupana unfair trade practice. Poora paisa wapas, Oct 2012 se 9% saalana byaaj ke saath.
Pehle pakdo: EC (sirf registered deals dikhata hai), RERA par booked units, 10% se zyada dene se pehle registered agreement, aur khud jaake dekho flat mein kaun hai.

Comment TITLE, main aapko checklist bhej dunga.
Yeh us dost ko bhejo jo builder se flat book kar raha hai.

{GEN}
{SRC}
#ScamAlert #PropertyFraud #RERA #HomeBuyers #TrueYards"""
fb=f"""Scam Alert #2: registry aapki, home loan aapka, aur flat mein pehle se koi aur.

Patna ke ek couple ne October 2012 mein lagbhag ₹42.71 lakh ka flat registry karwaya, ₹28.40 lakh ke home loan ke saath. Baad mein pata chala ki builder 2011 mein hi wahi flat kisi aur ko bech chuka tha.
National consumer commission ne January 2024 mein complaint khaarij kar di. 26 November 2026 ko Patna High Court ne woh order palat diya: poora paisa wapas, October 2012 se 9% saalana byaaj ke saath.

Paisa dene se pehle 4 check:
1. Encumbrance certificate (sirf registered deals dikhata hai)
2. RERA project page par booked units
3. 10% se zyada dene se pehle registered agreement
4. Khud jaake dekho, flat mein kaun hai

Jo builder se flat book kar raha hai, unke saath share kariye.
{GEN}
{SRC}"""
yt=f"""Scam Alert #2: Patna ke ek couple ne 2012 mein flat ki registry karwayi, par builder wahi flat 2011 mein kisi aur ko bech chuka tha. Patna High Court (26 Nov 2026): poora paisa wapas, 9% saalana byaaj ke saath. Aur 4 check jo double sale ko pehle pakadte hain: EC, RERA booked units, 10% rule, aur site visit.

Real estate explained, every morning: https://trueyards.in
{GEN}
{SRC}"""
th="₹42 lakh diye, registry bhi ho gayi, par flat mein pehle se doosri family thi. Patna High Court ne 14 saal baad poora paisa 9% byaaj ke saath wapas karne ko kaha. Aapne flat lene se pehle EC nikalwaya tha? #PropertyFraud"
x="Builder ne ek hi flat do logon ko becha. 14 saal baad Patna High Court: poora paisa wapas, 9% byaaj ke saath. Flat lene se pehle EC, RERA booked units aur khud ka site visit, teeno zaroori."
li=f"""Scam Alert #2: one flat, two buyers, 14 years.
A couple in Patna registered a flat in October 2012 for about ₹42.71 lakh, with a ₹28.40 lakh home loan. The builder had already agreed to sell the same flat to someone else in 2011.
The national consumer commission dismissed their complaint in January 2024 as not maintainable after the sale deed. On 26 November 2026 the Patna High Court set that aside, called the double allotment a deficiency in service and its concealment an unfair trade practice, and ordered a full refund with 9% a year from October 2012.
Four checks before paying a builder: the encumbrance certificate (it shows registered transactions only), the booked units on the RERA project page, a registered agreement before paying more than 10% (RERA s.13), and a visit to the exact unit.
{SRC} {GEN}
Should a registered sale deed end a builder's responsibility?"""
P="2026-12-18-morning-"; v=RAW+"reel.mp4"; t="Scam Alert #2: one flat, sold twice"
R={f"meta/requests/{P}ig.json":{"op":"ig_reel","video_url":v,"cover_url":RAW+"cover-ig.jpg","caption":ig,"share_to_feed":True},
f"meta/requests/{P}fb.json":{"op":"fb_reel","video_url":v,"description":fb},
f"social/requests/{P}yt.json":{"op":"yt_short","video_url":RAW+"reel-yt.mp4","title":"₹42 lakh diye, flat mein pehle se doosri family | Scam Alert #2","description":yt,"tags":["property fraud","double sale flat","encumbrance certificate","RERA","real estate India","scam alert"],"privacy":"public","thumb_url":RAW+"cover-ig.jpg"},
f"social/requests/{P}threads.json":{"op":"threads_post","video_url":v,"text":th},
f"social/requests/{P}x.json":{"op":"x_post","video_url":RAW+"reel-x.mp4","text":x},
f"social/requests/{P}li.json":{"op":"li_post","video_url":v,"title":t,"text":li}}
json.dump(R,open("publish_requests.json","w"),indent=1,ensure_ascii=False); open("caption.txt","w").write(ig)
open("captions.md","w").write("# Scam Alert #2: captions per platform (18 Dec 2026 morning)\n\nClaim ledger and sources: plans/2026-12-18/morning/plan.md. Stock clips: Pixabay, page URLs in stock/results/ty1218b.json and ty1217.json. Patna photo: Unsplash 6MFeCHa7JKQ, Priyanshu Singh.\n\n"+"\n\n".join(f"## {k}\n\n{r.get('title','')}\n\n{r.get('caption') or r.get('description') or r.get('text')}" for k,r in R.items()))
print(len(th),len(x),"—" in json.dumps(R,ensure_ascii=False))
