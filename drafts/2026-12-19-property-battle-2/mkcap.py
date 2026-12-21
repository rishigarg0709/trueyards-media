import json
D="https://raw.githubusercontent.com/rishigarg0709/trueyards-media/main/drafts/2026-12-19-property-battle-2/"
SRC="Sources: ANAROCK (Q2 2026); JLL (Q2 2026); ThePrint (29 Nov 2026)."
ig=f"""Property Battle #2: Gurgaon 24% mehenga. Phir bhi Noida jeeta.

Daam: Gurgaon ₹13,350 per sq ft, Noida ₹10,780.
2019 se badhat: Noida 125%, Gurgaon 117%.
Rent yield: Gurgaon 4.3%, Noida 3.9%.
Office demand: Gurgaon 56%, Noida 30%. Direct Delhi metro: Noida 2 line, Gurgaon 1.

Score sirf in 5 rounds ka hai. Aap kiski side ho? Comment mein batao.
Gurgaon waale dost ko bhejo.

General information, not investment advice.
{SRC} Footage: Pixabay, Unsplash.
#Gurgaon #Noida #PropertyBattle #RealEstateIndia #TrueYards"""
fb=f"""Property Battle #2: NCR ki sabse purani behas, Gurgaon ya Noida?

Humne paanch cheezein number se dekhi. Sasta hone mein, 2019 ke baad daam badhne mein aur Delhi se seedhi metro lines mein Noida aage raha. Kiraye ki kamai (4.3% vs 3.9%) aur office ki maang (NCR ke net absorption ka 56% vs 30%) mein Gurgaon.
Final score: Noida 3, Gurgaon 2. Criteria badloge toh winner bhi badal sakta hai.

Aapke parivaar mein kaun kahan rehna chahta hai? Unke saath share kariye.
General information, not investment advice.
{SRC} Footage: Pixabay, Unsplash."""
ytt="Gurgaon vs Noida: price, rent yield, metro compared (2026) | Property Battle #2"
yt=f"""Gurgaon vs Noida property comparison in 5 rounds, with Q2 2026 data.
1. Average price: Gurgaon ₹13,350 per sq ft, Noida ₹10,780 per sq ft
2. Price growth, 2019 to Q2 2026: Gurgaon 117%, Noida 125%
3. Rental yield: Gurgaon 4.3%, Noida 3.9%
4. Share of NCR office net absorption, Q2 2026: Gurgaon 56%, Noida 30%
5. Direct Delhi Metro lines: Gurgaon 1 (Yellow), Noida 2 (Blue, Magenta)
The verdict covers these 5 criteria only.

Real estate explained, every morning: https://trueyards.in
General information, not investment advice.
{SRC} Footage: Pixabay, Unsplash."""
th="Gurgaon ka flat Noida se 24% mehenga hai, par 2019 se daam Noida mein zyada badhe (125% vs 117%). Rent yield aur office demand mein Gurgaon aage. Hamare 5 rounds mein Noida 3-2 se jeeta. Aap kaunsa round add karoge? #PropertyBattle"
x="Gurgaon ₹13,350 per sq ft. Noida ₹10,780. 2019 se badhat: Gurgaon 117%, Noida 125%. Rent yield: Gurgaon 4.3%, Noida 3.9%. (ANAROCK, Q2 2026)"
lit="Property Battle #2: Gurugram or Noida, on five measures"
li=f"""Paying a 24% premium for Gurugram over Noida buys yield and office depth, not faster price growth.
ANAROCK's Q2 2026 averages put Gurugram at ₹13,350 per sq ft and Noida at ₹10,780. Since 2019, prices rose 117% and 125% respectively.
Gurugram leads on rental yield (4.3% against 3.9%) and took 56% of NCR's office net absorption in Q2 2026, against 30% for Noida (JLL).
Noida has two direct Delhi Metro lines; Gurugram has one.
On these five measures Noida leads 3 to 2. City averages hide large differences between micro-markets, and a different set of criteria can change the result.
{SRC} Footage: Pixabay, Unsplash. General information, not investment advice.
Which measure would carry the most weight in your decision?"""
open("caption.txt","w").write(ig)
open("captions.md","w").write(f"""# Property Battle #2: captions per platform (19 Dec 2026 morning)

Claim ledger: (1) Gurgaon costs about 24% more than Noida, yet Noida wins 3 of 5 rounds. (2) Proof: ANAROCK Q2 2026 (price, growth, yield), JLL Q2 2026 (office net absorption), ThePrint 29 Nov 2026 (direct metro lines). (3) Caveat: city averages; verdict on these 5 criteria only.
Visual sources: Unsplash 2026-12-19-gurgaon (Richard Khuptong), -cybercity (Vishal Kumar), -highrise (Aman Upadhyay); Pixabay id-125777, id-374293; generated illustration 2026-12-19-morning-1.

## IG\n\n{ig}\n\n## FB\n\n{fb}\n\n## YT\n\n{ytt}\n\n{yt}\n\n## THREADS\n\n{th}\n\n## X\n\n{x}\n\n## LI\n\n{lit}\n\n{li}\n""")
R={"meta/requests/2026-12-22-morning-ig.json":{"op":"ig_reel","video_url":D+"reel.mp4","cover_url":D+"cover-ig.jpg","caption":ig,"share_to_feed":True},
"meta/requests/2026-12-22-morning-fb.json":{"op":"fb_reel","video_url":D+"reel.mp4","description":fb},
"social/requests/2026-12-22-morning-yt.json":{"op":"yt_short","video_url":D+"reel-yt.mp4","title":ytt,"description":yt,"tags":["gurgaon vs noida","noida property price","gurgaon property price","rental yield","real estate India"],"privacy":"public","thumb_url":D+"cover-ig.jpg"},
"social/requests/2026-12-22-morning-threads.json":{"op":"threads_post","video_url":D+"reel.mp4","text":th},
"social/requests/2026-12-22-morning-x.json":{"op":"x_post","video_url":D+"reel-x.mp4","text":x},
"social/requests/2026-12-22-morning-li.json":{"op":"li_post","video_url":D+"reel.mp4","title":lit,"text":li}}
json.dump(R,open("publish_requests.json","w"),indent=1,ensure_ascii=False); print(len(th),len(x),len(ytt))
