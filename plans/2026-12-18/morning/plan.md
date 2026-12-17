> BATCH NOT YET CONFIRMED: jobs/prep-2026-12-18.json and fetch/2026-12-18.txt were pushed 17 Dec about 22:30 IST; after about 5 minutes the cloud-media and fetch-images runs had not yet consumed them (the stock-search run for ty1218 finished first and all stock clips are in library/stockvideo/ty1218-*). If batches/done/prep-2026-12-18.json and library/stock/2026-12-18-* are missing when you build, generate this slot's images the normal way and download the listed Unsplash photos yourself.
> VOICE CHECK FIRST: ElevenLabs refused every take on 17 Dec evening (HTTP 401 payment_required, NeedsRishi N133 Open). Before building, run one short test voice job. If it still fails, follow D5 (say so in the run report and Activity row, no silent fallback to another voice) and the face-reel fallback rule in SERIES_PLAYBOOK.
> BATCH: images ordered in jobs/prep-2026-12-18.json (batch prep-2026-12-18). Check batches/done/prep-2026-12-18.json or library/media for 2026-12-18-morning-*; if missing, generate this slot's images the normal way.

# 2026-12-18 morning (Fri 08:30 IST, avatar face reel, red accent): Scam Alert #2

Written by the nightly planner on 17 Dec 2026, about 22:50 IST. D128 applies: Hinglish, Rishi's cloned voice, explainer world look, format A with a keyword kit.

- Series and episode: **Scam Alert #2** (#1 was the Kalyan-Dombivli RERA case, 14 Dec; Friday morning per D127).
- Topic: the double sale. A Patna couple bought a flat by registered sale deed on 3 Oct 2012 for about ₹42.71 lakh with a ₹28.40 lakh home loan, then found the builder had already agreed to sell the same flat in March 2011 to someone else who was in occupation. The national consumer commission dismissed their complaint in Jan 2024 as not maintainable after the sale deed; the Patna High Court on 26 Nov 2026 set that aside, called it deficiency in service and an unfair trade practice, and ordered a full refund with 9% a year from Oct 2012 within three months. Then the 4 checks that catch a double sale before you pay.
- **Format: A** (buyer trap + law + keyword kit), about 59 s (153 words at 2.6 words a second).
- **Topic filter:** money pain (₹42 lakh and 14 years stuck), proof on screen (Patna HC judgment 26 Nov 2026, RERA s.13 and s.11), debate (people argue whether a registry ends the builder's responsibility). Passes 3. Answers the audience question logged in the 14 Dec scan (queue line "He bought a flat in 2012 and found another family living in it").
- **No names on screen or in voice or caption:** the builder, the buyers, the earlier buyer and the project are NOT named, so no HOLD-REVIEW and no NeedsRishi row is needed (the gate applies only to Scam Alert reels that name a company or person). If an editor wants to show the judgment, blur the party names.
- Story type: real court case as a cold open, then a checklist (story-first trap).
- **Look:** explainer world (reels/_explainer), accent **RED #FF4B3E** (Scam Alert), "slot_colour": "red". Frame 0 bright real footage with the hook on it (D1, first 2 s YAVG at least 90). Tracker panel on the right: the 4-point checklist lighting up in lines 6 and 7.
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, settings from brand/rishi/VOICE.md), Hinglish text. Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183 (FACE and SPLIT lines only).
- **Cover:** `series_cover.cjs` spec `{"series":"scam","ep":2,"slot_colour":"red","title":"₹42 lakh diye. Flat mein <mark>doosri family</mark>."}`.
- **Keyword kit: TITLE** (kits/TITLE.pdf, source kits/TITLE.md, made tonight).
- Send test: yes, to anyone booking a flat from a builder this year; family groups where someone is paying a booking amount.
- Why it differs from the last 6 reels: the last 6 were Matheran car ban, Camellias penthouse (failed, not published), mutation after registry, Delhi circle rates, Jewar land, Bengaluru bus stand; none is about a builder selling one flat twice. Different from today's evening (3D-printed building) and midday (Mumbai reclamation).
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Next: Scam Alert #3, fake RERA number kaise pakdein" (Monday 21 Dec).

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | ₹42 lakh diye. Flat mein pehle se doosri family. | 9 | 10 | 9 | **28 CHOSEN** (₹42.71 lakh paid; the earlier buyer was in occupation per Law Chakra and Patna Press) |
| 2 | Registry aapki. Flat kisi aur ka. | 8 | 9 | 7 | 24 (overstates: the court did not rule on who owns it) |
| 3 | Ek flat, do kharidaar, 14 saal ka case. | 7 | 8 | 10 | 25 |
| 4 | Builder ne ek flat do baar becha. | 6 | 8 | 10 | 24 (plain restatement) |
| 5 | EMI chal rahi thi. Ghar mein koi aur tha. | 8 | 9 | 9 | 26 |

## Facts and sources (verified 17 Dec 2026, at least 2 sources each)
1. Patna High Court, judgment 26 Nov 2026, single judge, CWJC 5423 of 2024: flat in Kankarbagh, Patna; registered sale deed 3 Oct 2012; price about ₹42.71 lakh (₹42,71,454); ₹28.40 lakh bank loan. Law Chakra 7 Dec 2026 (https://lawchakra.in/high-court/patna-high-court/patna-high-court-refund/); Patna Press 7 Dec 2026 (https://patnapress.com/patna-high-court-builder-refund-doctor-couple-flat-sold-twice/); AIR News 13 Dec 2026 (https://www.airnews.in/articles/fb9bd92d0c-patna-high-court-orders-builder-refund-42-71-lakh-at-9-after-double-flat-sale).
2. Earlier deal: an agreement with another buyer in March 2011, who was already in occupation. Law Chakra; Patna Press; 10bmnews 13 Dec 2026 (https://10bmnews.com/man-buys-a-flat-for-rs-42-71-lakh-in-2012-and-finances-it-through-home-loan-emis-but-when-he-goes-to-claim-possession-he-finds-another-family-living-there-with-sale-deed-of-2011-patna-hc-orders-buil/). Sources disagree on whether the 2011 document was registered: say only "2011 mein kisi aur ko bech chuka tha".
3. NCDRC order of 31 Jan 2024 dismissed the complaint as not maintainable because the consumer relationship was said to end with the sale deed. Law Chakra; Patna Press; 10bmnews. (Sources disagree on what the state commission did: do not mention it.)
4. HC: double allotment is deficiency in service and concealing it is an unfair trade practice; full refund of the sale consideration with 9% a year from Oct 2012 till payment, within three months. Law Chakra; AIR News; Patna Press; 10bmnews.
5. Encumbrance certificate shows only transactions registered in the sub-registrar records for the period searched; unregistered agreements to sell do not appear. 1acre.in (https://1acre.in/research/encumbrance-certificate-what-it-shows-misses); freefincal 5 Oct 2026 (https://freefincal.com/an-encumbrance-certificate-ec-is-not-conclusive/).
6. RERA Act 2016 s.13(1): a promoter cannot take more than 10% of the cost as advance or application fee without first entering into and registering a written agreement for sale. Act text (https://lddashboard.legislative.gov.in/sites/default/files/A2016-16_0.pdf); Housing.com on the HRERA order (https://housing.com/news/developers-cant-demand-advance-of-over-10-for-units-hrera).
7. RERA s.11(1)(b): the promoter must update the project page on the RERA website quarterly with the number and types of apartments or plots booked. Act text (above); MoHUA RERA FAQs (https://mohua.gov.in/upload/uploadfiles/files/FAQs-on-RERA(1).pdf).
Do NOT state: names of the builder, buyers, project or the earlier buyer; who keeps the flat now (sources disagree); any compensation or costs amount; that the 2011 deal was registered. Note: the 2012 sale was before RERA (2016); the RERA checks are for buyers today, say "aaj" if the editor needs a bridge.
On-screen source line: "Source: Patna High Court, 26 Nov 2026 (Law Chakra, AIR News); RERA Act 2016 s.11, s.13".

## Script (Hinglish, 153 words, about 59 s at 2.6 words/s)
1. [SPLIT] ₹42 lakh diye. Flat mein pehle se doosri family.
2. [VISUAL] Scam Alert number two. Patna, 2012. Ek couple ne registry karwayi, home loan liya, EMI shuru.
3. [VISUAL] Possession lene gaye, toh pata chala: builder wahi flat 2011 mein kisi aur ko bech chuka tha.
4. [FACE] Consumer commission ne complaint khaarij kar di. Registry ho gayi, case khatam.
5. [SPLIT] Phir 26 November 2026, Patna High Court: ek flat do logon ko bechna unfair trade practice hai. Poora paisa wapas, 2012 se 9% byaaj ke saath.
6. [VISUAL] Chaudah saal lage. Aap pehle pakdo. Ek: encumbrance certificate. Par EC sirf registered deals dikhata hai.
7. [VISUAL] Do: RERA site par booked units ki list. Teen: 10% se zyada dene se pehle registered agreement. Chaar: khud dekho, flat mein kaun hai.
8. [SPLIT] Yeh video us dost ko bhejo jo builder se flat book kar raha hai.
9. [FACE] Comment TITLE, main aapko checklist bhej dunga.
10. [FACE] TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face time (lines 1, 4, 5, 8, 9, 10): about 22 to 24 s, inside the 15 to 25 s target. Never say Rishi's name.

## Caption draft
Scam Alert #2: ₹42 lakh diye. Flat mein pehle se doosri family.

Patna, 2012: registry hui, home loan chala, par builder wahi flat 2011 mein kisi aur ko bech chuka tha.
Patna High Court, 26 Nov 2026: ek flat do logon ko bechna deficiency in service aur unfair trade practice. Poora paisa wapas, Oct 2012 se 9% byaaj ke saath.
Pehle pakdo: EC (sirf registered deals dikhata hai), RERA par booked units, 10% se pehle registered agreement, aur khud jaake dekho flat mein kaun hai.

Comment TITLE aur checklist DM mein paayein.
Yeh us dost ko bhejo jo builder se flat book kar raha hai.

General information, not legal advice.
Sources: Patna High Court judgment 26 Nov 2026 (Law Chakra, AIR News); RERA Act 2016.
#ScamAlert #PropertyFraud #RERA #HomeBuyers #TrueYards

## Shot list (avatar reel; SPLIT = 1080x960 top-half visual; real footage at least half the screen time)
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT | Frame 0: bright real footage of an Indian apartment block exterior in daylight, hook in big type, "doosri family" in a red block; quick push-in on one balcony with a light on | Pixabay stock (stock/requests/ty1218.json prefix ty1218-m-apartment) |
| 2 | VISUAL | Eyebrow "SCAM ALERT · 02"; "PATNA · 2012" date stamp; sale deed with stamp, then an EMI counter ticking | 2026-12-18-morning-1 crop A (deed), code-drawn counter (explainer.py tracker style) over Pixabay prefix ty1218-m-sign |
| 3 | VISUAL | A front door, a hand with keys stops; title card "2011: same flat, someone else" with two silhouette icons (no real people) | Pixabay prefix ty1218-m-door; code-drawn two-icon card |
| 4 | FACE | Face, captions at chest height; small eyebrow "CONSUMER COMMISSION · 2024: DISMISSED" | avatar |
| 5 | SPLIT | Top: Patna city real photo, then a document card "PATNA HIGH COURT · 26 NOV 2026" with "unfair trade practice" highlighted and "₹42.71 LAKH + 9% (from Oct 2012)" | Unsplash 2026-12-18-patna (library/stock), explainer.py document card |
| 6 | VISUAL | Eyebrow "01 / 04 · EC"; recreated sub-registrar EC sheet listing "registered deals only", an empty row labelled "unregistered agreement: not shown"; tracker lights 1 | explainer.py web_frames(site="igrs / sub-registrar", title="ENCUMBRANCE CERTIFICATE", accent="red") over 2026-12-18-morning-2 crop B |
| 7 | VISUAL | Eyebrow "02 / 04" to "04 / 04"; recreated RERA project page with "Units booked" table; "10%" with "REGISTERED AGREEMENT FIRST"; then real footage of a person walking up a stairwell to a flat door (no face); tracker lights 2, 3, 4 | explainer.py web_frames(site="rera.bihar.gov.in", title="PROJECT DETAILS", result="Units booked: updated quarterly", accent="red"); Pixabay prefix ty1218-m-stairs |
| 8 | SPLIT | Top: family carrying moving boxes into a building (stock, no close faces) | Pixabay prefix ty1218-m-moving |
| 9 | FACE | Face; big "TITLE" in a red block | avatar |
| 10 | FACE | Follow card: "Every morning · 8:30 am", "Next: Scam Alert #3" | card |

## Images (batch prep-2026-12-18)
- 2026-12-18-morning-1: desk with a stamped sale deed, a home loan file and a single flat key on a ring, bright window light (crops: A deed with stamp, B loan file and key, C key alone)
- 2026-12-18-morning-2: bright sub-registrar office counter with stacked registers and a printed certificate sheet, nobody's face visible (crops: A counter wide, B certificate sheet close, C register spines)

## Real photos and stock video
- fetch/2026-12-18.txt: 2026-12-18-patna (Unsplash 6MFeCHa7JKQ, Priyanshu Singh, Patna; Unsplash licence).
- Stock video: stock/requests/ty1218.json (Pixabay Content License): prefixes ty1218-m-apartment, ty1218-m-sign, ty1218-m-door, ty1218-m-stairs, ty1218-m-moving. The build run logs each page URL from stock/results/ty1218.json.
