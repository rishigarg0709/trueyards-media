import json
D="https://raw.githubusercontent.com/rishigarg0709/trueyards-media/main/drafts/2026-12-20-property-battle-1-remix/"
SRC="Sources: Housing.com research; Business Today (Oct 2026); BankBazaar (Jul 2026); Tata Capital."
ig=f"""Property Battle #1: Papa bole plot lo. Score bola flat. (Remix)

Daam: plot tez badha. Plot.
Rent: khaali plot se ₹0. Flat.
Loan: flat par aam taur par zyada. Flat.
Tax: plot loan par chhoot ghar banne tak nahi. Flat.
Marzi: apna naksha. Plot.

Score sirf in 5 rounds ka hai: flat 3, plot 2. Aap kiski side ho? Comment mein batao.

General information, not investment or tax advice.
{SRC}
#PlotVsFlat #PropertyBattle #HomeBuying #RealEstateIndia #TrueYards"""
fb=f"""Property Battle #1 (Remix): Plot lein ya flat? Har ghar ki behas.

Plot ke daam flat se tez badhe hain, aur ghar apne nakshe se banta hai. Lekin khaali plot se rent nahi aata, bank aam taur par flat par zyada loan dete hain, aur plot loan par tax chhoot ghar banne tak nahi milti.
In 5 rounds mein score: flat 3, plot 2. Aapki zaroorat alag ho toh winner bhi alag ho sakta hai.

Aapke ghar mein kaun kis side hai? Papa ko bhi bhejiye.
General information, not investment or tax advice.
{SRC}"""
ytt="Plot vs flat: price growth, rent, loan, tax compared | Property Battle #1 Remix"
yt=f"""Plot or flat? Five quick rounds for Indian home buyers (Hinglish).
1. Price growth since 2015, 8 cities: plots about 7% a year, flats about 2% (Housing.com research)
2. Rent: an empty plot earns none
3. Loan size: home loans up to 90% of value, plot loans about 70 to 80%, depending on the bank and loan size
4. Tax: no benefit on a plot loan until the house is built; rules depend on your tax regime
5. Freedom: on a plot you build your own plan, within building rules
Score on these 5 rounds only: flat 3, plot 2.

Real estate explained, every morning: https://trueyards.in
General information, not investment or tax advice.
{SRC} Footage: Pixabay."""
th="Papa bole plot lo. Humne 5 rounds mein dekha: daam aur marzi mein plot aage, rent, loan aur tax mein flat. Score flat 3, plot 2. Aapke ghar mein kaun kis side hai? #PlotVsFlat"
x="Plot vs flat, 5 rounds. Daam: plot. Rent: flat (khaali plot = ₹0). Loan size: flat. Tax chhoot: flat. Apna naksha: plot. Flat 3, plot 2. Aap kiski side ho?"
lit="Property Battle #1 Remix: plot or flat, on five measures"
li=f"""Plots have appreciated faster than flats. On cash flow and financing, the flat still comes out ahead.
Housing.com research puts plot price growth at about 7% a year since 2015 across eight cities, against about 2% for apartments.
An undeveloped plot earns no rent while it is held. Lenders typically fund up to 90% of a home's value and about 70 to 80% of a plot's, depending on the bank and loan size. Tax benefits on a plot loan wait until the house is built.
The plot's other advantage is control: the owner decides what gets built, within local building rules.
On these five measures the flat leads 3 to 2. A buyer who weighs growth or control more heavily could fairly reach the opposite answer.
{SRC} General information, not investment or tax advice.
Which measure matters most in your own decision?"""
open("captions.md","w").write(f"""# Property Battle #1 Remix: captions per platform (20 Dec 2026 morning)

Claim ledger: (1) the flat wins 3 of 5 stated rounds although plots grew faster. (2) Proof: Housing.com research, Business Today 29 Oct 2026, BankBazaar 17 Jul 2026, Tata Capital. (3) Caveat: these 5 rounds only, loan share varies by bank and loan size, tax by regime.
Visual sources: Pixabay id-168801, id-35932, id-3928, id-116693, id-133494; generated illustration 2026-12-20-morning-1.

## IG\n\n{ig}\n\n## FB\n\n{fb}\n\n## YT\n\n{ytt}\n\n{yt}\n\n## THREADS\n\n{th}\n\n## X\n\n{x}\n\n## LI\n\n{lit}\n\n{li}\n""")
P="2026-12-20-morning"
R={f"meta/requests/{P}-ig.json":{"op":"ig_reel","video_url":D+"reel.mp4","cover_url":D+"cover-ig.jpg","caption":ig,"share_to_feed":True},
f"meta/requests/{P}-fb.json":{"op":"fb_reel","video_url":D+"reel.mp4","description":fb},
f"social/requests/{P}-yt.json":{"op":"yt_short","video_url":D+"reel-yt.mp4","title":ytt,"description":yt,"tags":["plot vs flat","plot or flat","plot loan","home loan India","real estate India"],"privacy":"public","thumb_url":D+"cover-ig.jpg"},
f"social/requests/{P}-threads.json":{"op":"threads_post","video_url":D+"reel.mp4","text":th},
f"social/requests/{P}-x.json":{"op":"x_post","video_url":D+"reel-x.mp4","text":x},
f"social/requests/{P}-li.json":{"op":"li_post","video_url":D+"reel.mp4","title":lit,"text":li}}
json.dump(R,open("publish_requests.json","w"),indent=1,ensure_ascii=False); print(len(th),len(x),len(ytt))
