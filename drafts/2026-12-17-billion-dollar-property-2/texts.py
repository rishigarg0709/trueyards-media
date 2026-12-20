"""Per-platform texts and publish request files for Billion Dollar Property #2. Usage: python3 texts.py"""
import json
SLUG = "drafts/2026-12-17-billion-dollar-property-2"; RAW = f"https://raw.githubusercontent.com/rishigarg0709/trueyards-media/main/{SLUG}"
SRC = "Sources: Business Standard, The Tribune (Dec 2024); GeoSquare, The Realty Today (Nov 2025). Figures as reported from registration data."
IG = f"""Billion Dollar Property #2: Is flat ki sirf stamp duty: ₹13 crore.

DLF The Camellias, Golf Course Road, Gurugram. Dec 2024: ek 16,290 sq ft penthouse ₹190 crore mein register hua (reported).
Super area pe lagbhag ₹1.18 lakh per sq ft. 2014 launch pe rate tha ₹22,500.
2025 mein bhi deals: ek flat ₹100 crore, chaar flat milake ₹270 crore.

₹1.18 lakh per sq ft: worth it ya pagalpan? Comment mein batao.
Yeh us dost ko bhejo jo kehta hai Gurgaon pagal ho gaya hai.

Education only, not investment advice.
{SRC} Footage: Pixabay, Unsplash.
#BillionDollarProperty #Gurugram #LuxuryRealEstate #RealEstateIndia #TrueYards"""
FB = f"""Gurugram ka ek flat, aur sirf uski stamp duty ₹13 crore.

December 2024 mein DLF The Camellias (Golf Course Road) ka ek 16,290 sq ft penthouse ₹190 crore mein register hua, reports ke hisaab se.
Yeh super area pe lagbhag ₹1.18 lakh per sq ft banta hai. Jab 2014 mein yahan pehli baar flats bike the, rate ₹22,500 per sq ft tha (bare shell). Yaani dus saal mein lagbhag paanch guna.
Reports teen wajah batati hain: golf course ka khula view, hotel jaisi services, aur khareedne wale jo abhi bhi aa rahe hain. Aug 2025 mein ek flat ₹100 crore, Sep 2025 mein chaar flat milake ₹270 crore.

Aapko kya lagta hai, itni keemat sahi hai?
Education only, not investment advice.
{SRC}"""
YT_T = "₹190 crore ka flat, ₹13 crore stamp duty: DLF Camellias Gurugram | Billion Dollar Property #2"
YT_D = f"""Gurugram ke DLF The Camellias mein Dec 2024 mein ek 16,290 sq ft penthouse ₹190 crore mein register hua: stamp duty lagbhag ₹13 crore, rate lagbhag ₹1.18 lakh per sq ft. 2014 launch rate tha ₹22,500 per sq ft. Itni keemat kyun, aur 2025 ki deals kya kehti hain.

Real estate explained, every evening: https://trueyards.in
Education only, not investment advice.
{SRC}"""
TH = "Gurugram mein ek flat ki sirf stamp duty ₹13 crore. Dec 2024 mein DLF Camellias ka penthouse ₹190 crore mein register hua, lagbhag ₹1.18 lakh per sq ft. 2014 mein yahin ka rate ₹22,500 tha. Aapke hisaab se: worth it ya pagalpan? #Gurugram"
X = "Ek Gurugram flat ki sirf stamp duty: ₹13 crore. DLF Camellias penthouse, ₹190 crore (Dec 2024, reported). Rate lagbhag ₹1.18 lakh per sq ft; 2014 launch rate ₹22,500. Dus saal mein lagbhag 5 guna."
LI_T = "Billion Dollar Property #2: the ₹190 crore Gurugram penthouse"
LI = f"""At ₹1.18 lakh per sq ft, what exactly is a buyer paying for?
In December 2024 a 16,290 sq ft penthouse at DLF The Camellias, Golf Course Road, Gurugram was registered at ₹190 crore, with stamp duty of about ₹13 crore (reported).
The first units here sold in 2014 at about ₹22,500 per sq ft, bare shell: the 2024 resale is roughly five times that launch rate.
Reports point to three drivers: the golf course frontage, hotel-style services, and depth of demand (one unit at ₹100 crore in Aug 2025, four units at ₹270 crore in all in Sep 2025).
{SRC} Education only, not investment advice.
How do you value scarcity like a golf view against comparable towers a few kilometres away?"""
for t in (IG, FB, YT_T, YT_D, TH, X, LI, LI_T):
    assert "AI" not in t.replace("RAIL", "") and "\u2014" not in t
assert len(TH) < 500 and len(X) < 270 and len(YT_T) <= 100
R = {
 "meta/requests/2026-12-21-evening-ig.json": {"op": "ig_reel", "video_url": f"{RAW}/reel.mp4", "cover_url": f"{RAW}/cover-ig.jpg", "caption": IG, "share_to_feed": True},
 "meta/requests/2026-12-21-evening-fb.json": {"op": "fb_reel", "video_url": f"{RAW}/reel.mp4", "description": FB},
}
S = {
 "social/requests/2026-12-21-evening-yt.json": {"op": "yt_short", "video_url": f"{RAW}/reel-yt.mp4", "title": YT_T, "description": YT_D, "tags": ["DLF Camellias", "Gurugram penthouse", "Golf Course Road", "stamp duty", "luxury real estate India"], "privacy": "public", "thumb_url": f"{RAW}/cover-ig.jpg"},
 "social/requests/2026-12-21-evening-threads.json": {"op": "threads_post", "video_url": f"{RAW}/reel.mp4", "text": TH},
 "social/requests/2026-12-21-evening-x.json": {"op": "x_post", "video_url": f"{RAW}/reel-x.mp4", "text": X},
 "social/requests/2026-12-21-evening-li.json": {"op": "li_post", "video_url": f"{RAW}/reel.mp4", "title": LI_T, "text": LI},
}
json.dump({**R, **S}, open("publish_requests.json", "w"), indent=1, ensure_ascii=False)
open("caption.txt", "w").write(IG)
md = "# Billion Dollar Property #2: captions per platform (planned for 21 Dec 2026 evening)\n\nClaim ledger: (1) A DLF The Camellias penthouse was registered at ₹190 crore in Dec 2024, stamp duty about ₹13 crore. (2) Proof: Business Standard, The Tribune, Aurum PropTech (Dec 2024); 2025 deals: GeoSquare, Realty Today. (3) Caveat: reported registration figures; 2014 launch rate vs a 2024 penthouse resale.\n\n"
for k, v in (("IG caption", IG), ("FB description", FB), ("YT title", YT_T), ("YT description", YT_D), ("THREADS text", TH), ("X text", X), ("LI title", LI_T), ("LI text", LI)):
    md += f"## {k}\n\n{v}\n\n"
open("captions.md", "w").write(md)
print("ok", len(TH), len(X))
