> BATCH NOT YET CONFIRMED: jobs/prep-2026-12-18.json and fetch/2026-12-18.txt were pushed 17 Dec about 22:30 IST; after about 5 minutes the cloud-media and fetch-images runs had not yet consumed them (the stock-search run for ty1218 finished first and all stock clips are in library/stockvideo/ty1218-*). If batches/done/prep-2026-12-18.json and library/stock/2026-12-18-* are missing when you build, generate this slot's images the normal way and download the listed Unsplash photos yourself.
> VOICE CHECK FIRST: ElevenLabs refused every take on 17 Dec evening (HTTP 401 payment_required, NeedsRishi N133 Open). Run one short test voice job before building; if it still fails, follow D5 (report it, no silent fallback) and the face-reel fallback rule.
> BATCH: images ordered in jobs/prep-2026-12-18.json (batch prep-2026-12-18). Check batches/done/prep-2026-12-18.json or library/media for 2026-12-18-evening-*; if missing, generate this slot's images the normal way.

# 2026-12-18 evening (Fri 18:00 IST, avatar face reel per D139, teal accent): Built Different #1

Written by the nightly planner on 17 Dec 2026, about 23:00 IST. D128 applies (Hinglish, Rishi's cloned voice, explainer world). D139: the evening is an avatar face reel again (faceless only if HeyGen credits are under 40 or the render fails twice).

- Series and episode: **Built Different #1** (new series, starts at #1; Friday evening per D127).
- Topic: India's first 3D-printed post office, Cambridge Layout, Bengaluru: 1,021 sq ft, built in about 43 days against the usual 6 to 8 months, walls printed layer by layer by a robotic printer, reported cost about ₹23 to 26 lakh, 30 to 40% below conventional. What it proves and what it does not yet prove for homes.
- **Format: D** ("kyun / kaise" explainer told like a scene), about 75 s (195 words at 2.6 words a second).
- **Topic filter:** famous anchor (India Post, Bengaluru, a building inaugurated by the Union minister, public record), proof on screen (1,021 sq ft, 43 days, ₹23 to 26 lakh from 3 to 5 reports), aspiration (future cheaper homes), debate (would you live in a printed house?). Passes 4.
- Story type: how it was built (technology reveal), not a tour.
- **Names:** India Post and IIT Madras are public bodies and may be named; the construction company is NOT named in voice, caption or screen (Built Different is not in the D127 named-company exception).
- **Look:** explainer world (reels/_explainer), accent **TEAL #28C39D**, "slot_colour": "evening". Frame 0 bright real footage of a 3D concrete printer laying a bead (stock video) with the hook on it (D1). Tracker panel on the right: "43 DIN" day counter that fills, then "₹" cost bar vs conventional.
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, VOICE.md settings), Hinglish. Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183 (FACE and SPLIT lines only).
- **Cover:** `series_cover.cjs` spec `{"series":"different","ep":1,"slot_colour":"evening","title":"43 din. Deewarein <mark>printer</mark> ne chhaapi."}`.
- **Keyword kit: none** (format D ends with a debate question).
- Send test: yes, to the friend planning to build a house or who works in construction.
- Why it differs from the last 6 reels: none of the last 6 (Matheran, Camellias, mutation, circle rates, Jewar, Majestic bus stand) is about construction technology. Different from today's morning (double sale) and midday (Mumbai reclamation).
- Next (follow card only, never voiced): "Every evening · 6 pm", "Next Friday: Built Different #2, Burj Khalifa hawa mein kaise khada rehta hai".

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | 43 din mein bani building. Deewarein ek printer ne chhaapi. | 9 | 6 | 9 | **24 CHOSEN** (43 days per 3 sources, 45 per one; walls printed per all) |
| 2 | Is post office ki deewarein kisi mistri ne nahi banayi. | 8 | 5 | 8 | 21 |
| 3 | 8 mahine ka kaam, 43 din mein. | 7 | 6 | 8 | 21 |
| 4 | ₹23 lakh ki building, 40% sasti, printer se. | 6 | 7 | 7 | 20 (cost sources disagree) |
| 5 | Bengaluru mein ek building print hui hai. | 7 | 4 | 10 | 21 |

## Facts and sources (verified 17 Dec 2026, at least 2 sources each)
1. Inaugurated 18 Aug 2023, Cambridge Layout, Bengaluru; the minister called it "a technology demonstrator". Deccan Herald / PTI 18 Aug 2023 (https://www.deccanherald.com/india/karnataka/bengaluru/ka-3d-post-office-inauguration-2652099); Decrypt 31 Aug 2023 (https://decrypt.co/154399/india-opens-a-3d-printed-post-office-boosting-hopes-for-housing).
2. 1,021 sq ft. 3D Printing Industry 30 Aug 2023 (https://3dprintingindustry.com/news/lt-and-iit-madras-develop-indias-first-3d-printed-post-office-in-just-43-days-224284/); Deccan Herald; The Engineer (https://theengineer.co.uk/content/news/india-unveils-world-s-first-3d-printed-post-office).
3. 43 days, two days ahead of schedule (3DPI, The Engineer, Decrypt; Deccan Herald says 45). Conventional: 6 to 8 months (3DPI, Deccan Herald, Decrypt; The Engineer about 8).
4. A robotic printer deposits concrete layer by layer as per the approved design, with special fast-hardening concrete to bond the layers; no vertical joints; three-layer walls with inner reinforcement on a continuous reinforced concrete footing. Deccan Herald / PTI; 3DPI; Decrypt.
5. Cost about ₹23 lakh, 30 to 40% less (3DPI, Decrypt); about ₹26 lakh, roughly 40% less (The Engineer); KHL says cost cut by 40% (https://www.khl.com/news/l-t-construction-completes-3d-printed-building-in-india/8031159.article). On screen: "₹23 to 26 lakh (reports)" and "30 to 40% kam".
6. IIT Madras gave technical guidance (Deccan Herald; Decrypt says a collaboration with IIT Madras). Karnataka's Chief Postmaster General spoke of replicating it across 400 vacant sites in the state (3DPI quote; Decrypt also reports 400 places).
Do NOT state: that the roof was printed (unknown); "world's first" (only the sources' own claim); that IIT Madras approved or certified the design; that homes will be 40% cheaper.
On-screen source line: "Sources: Deccan Herald/PTI 18 Aug 2023; 3D Printing Industry; The Engineer".

## Script (Hinglish, 195 words, about 75 s at 2.6 words/s)
1. [SPLIT] 43 din mein bani building. Deewarein ek printer ne chhaapi.
2. [VISUAL] Built Different number one. Bengaluru, Cambridge Layout. August 2023 mein yahan ek post office khula, 1,021 square feet ka.
3. [FACE] Aisi building normal tareeke se chhe se aath mahine leti hai. Yeh 43 din mein khadi ho gayi.
4. [VISUAL] Kaise? Ek robotic printer, approved design ke hisaab se, concrete ki ek layer ke upar doosri layer bichhata gaya. Special concrete jo jaldi jamta hai, taaki har layer neeche wali se jud jaaye.
5. [VISUAL] Deewarein teen parat wali, andar reinforcement. Koi vertical joint nahi. Neeche normal reinforced concrete ki neev.
6. [SPLIT] Kharcha? Reports mein lagbhag ₹23 se 26 lakh, normal construction se 30 se 40 percent kam.
7. [VISUAL] IIT Madras ne technical guidance di. Aur Karnataka ke postal department ne aisi 400 khaali jagahon par yahi tareeka dohraane ki baat kahi.
8. [FACE] Lekin khud mantri ne ise technology demonstrator kaha. Aam ghar sach mein saste honge ya nahi, yeh abhi saabit hona baaki hai.
9. [SPLIT] Yeh video us dost ko bhejo jo apna ghar banwane ki soch raha hai.
10. [FACE] Aap 3D printed ghar mein rahoge? Haan ya na, comment mein batao.
11. [FACE] TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face time (lines 1, 3, 6, 8, 9, 10, 11): about 25 s; if HeyGen credits are tight, make line 8 SPLIT with the printed wall texture on top. Never say Rishi's name.

## Caption draft
Built Different #1: 43 din mein bani building. Deewarein ek printer ne chhaapi.

Bengaluru ka 3D printed post office: 1,021 sq ft, lagbhag 43 din, jabki normal tareeke se 6 se 8 mahine lagte.
Robotic printer ne concrete layer par layer bichhaya, teen parat wali deewarein, andar reinforcement.
Reported kharcha ₹23 se 26 lakh, 30 se 40% kam. Par abhi yeh ek demonstrator hai.

Aap 3D printed ghar mein rahoge? Haan ya na, comment mein batao.
Yeh us dost ko bhejo jo ghar banwane ki soch raha hai.

Sources: Deccan Herald/PTI (18 Aug 2023); 3D Printing Industry (30 Aug 2023); The Engineer.
#3DPrinting #Construction #Bengaluru #RealEstateIndia #TrueYards

## Shot list (avatar reel; SPLIT = 1080x960 top-half visual; real footage at least half the screen time)
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT | Frame 0: bright real footage of a construction 3D printer nozzle laying a concrete bead, hook in big type, "printer" in a teal block | Pixabay stock (stock/requests/ty1218.json prefix ty1218-e-printer) |
| 2 | VISUAL | Eyebrow "BUILT DIFFERENT · 01"; dark map of Bengaluru with a glowing pin "CAMBRIDGE LAYOUT"; "1,021 SQ FT" plan outline extruding into a curved single-storey building | explainer.py map helper + 2.5D extrude; then 2026-12-18-evening-1 crop A |
| 3 | FACE | Face; tracker: "43 DIN" vs "6 to 8 MAHINE" bars | avatar + code-drawn tracker |
| 4 | VISUAL | Real footage of printer passes, close on layer lines; diagram "LAYER 1, 2, 3..." stacking | Pixabay prefix ty1218-e-layers; explainer.py 2.5D layer stack |
| 5 | VISUAL | Cutaway of a wall: three skins with reinforcement, footing below labelled "REINFORCED CONCRETE FOOTING" | 2026-12-18-evening-2 crop B; explainer.py labels |
| 6 | SPLIT | Top: cost bar "₹23 to 26 lakh (reports)" vs conventional, "30 to 40% KAM" | code-drawn chart over 2026-12-18-evening-1 crop C |
| 7 | VISUAL | Real footage of an Indian city street with a post box / post office counter, then a map of Karnataka with "400 SITES (plan)" | Pixabay prefix ty1218-e-indiastreet; explainer.py map helper |
| 8 | FACE | Face; eyebrow "TECHNOLOGY DEMONSTRATOR" | avatar |
| 9 | SPLIT | Top: real footage of a house under construction in India (brick and RCC) | Pixabay prefix ty1218-e-house |
| 10 | FACE | Face; "HAAN / NA" two teal blocks | avatar |
| 11 | FACE | Follow card: "Every evening · 6 pm", "Next: Built Different #2" | card |

## Images (batch prep-2026-12-18)
- 2026-12-18-evening-1: bright exterior of a small single-storey building with curved, layered 3D-printed concrete walls, ribbed horizontal texture, Indian neighbourhood street, clear sky (crops: A full building, B curved wall corner, C wall texture close)
- 2026-12-18-evening-2: cutaway view of a 3D-printed concrete wall section showing three layered skins with steel reinforcement inside, sitting on a concrete footing, bright clean daylight on a site (crops: A full section, B reinforcement detail, C layer lines)

## Real photos and stock video
- Stock video: stock/requests/ty1218.json (Pixabay Content License): prefixes ty1218-e-printer, ty1218-e-layers, ty1218-e-indiastreet, ty1218-e-house. Page URLs land in stock/results/ty1218.json; log them in captions.md.
- fetch/2026-12-18.txt: 2026-12-18-concrete (Unsplash n1WAu1G02Og, Nick Kimel, concrete building texture; Unsplash licence) as a spare texture plate.
