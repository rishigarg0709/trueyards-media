> VOICE CHECK FIRST: ElevenLabs has refused every take since 17 Dec 16:56 IST (HTTP 401 payment_required, unpaid invoice, NeedsRishi N133 Open; last refusal 19 Dec 17:47). Run one short test voice job before building. If it still fails, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> BATCH NOT YET CONFIRMED (planner, 19 Dec about 22:40 IST): jobs/prep-2026-12-20.json (3 images) and fetch/2026-12-20.txt (3 Unsplash photos) were pushed at 22:30 IST (commit 12b4b17) and both workflow runs had started but not finished. Before building, check batches/pending or batches/done for prep-2026-12-20, library/media/2026-12-20-* and library/stock/2026-12-20-*. If the batch failed or is missing, generate this slot's images the normal way from the prompts in that job file; if the photos are missing, re-push the photo list from that commit.

# 2026-12-20 evening (Sun 18:00 IST, avatar face reel per D139, RED accent): Real Estate Disasters #1

Written by the nightly planner on 19 Dec 2026. D128 applies. If HeyGen credits are under 40 or the render fails twice, run the same script faceless with the same voice.

- Series and episode: **Real Estate Disasters #1** (first of the series, promised on the 15 Dec follow card).
- Topic: Amrapali, Noida. Auditors told the Supreme Court that flats were booked at ₹1 per sq ft while real buyers waited; on 15 Dec 2026 the court ordered promoters' properties attached and auctioned.
- **Format: D** ("kyun" story), about 64 s.
- **Short cut (L33: avatar reels of 47 s or less reach far more):** drop lines 5, 6 and 9, which leaves 132 words, about 51 s, or about 47 s at 1.08x. Use the short cut unless the full take holds under 60 s.
- **Topic filter:** money pain (people paid and did not get homes), proof on screen (Supreme Court 2019 and 15 Dec 2026), famous anchor (Amrapali), debate (would you buy a half-built flat?). Passes 4.
- Story type: a failed developer told through one absurd number, with this week's court order as the turn.
- Names: "Amrapali" and "NBCC" as public record (allowed for this series under D127). No HOLD-REVIEW, because that gate is for Scam Alert. **Name no promoter, auditor, judge or other person, in voice, text or picture.**
- **Look: explainer world (reels/_explainer)**, accent **RED #FF4B3E**, slot_colour **red**. Tracker on the right: timeline 2011 · 2019 · 2026.
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, VOICE.md settings). Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183, FACE and SPLIT lines only.
- **Cover:** `{"series":"disasters","ep":1,"slot_colour":"midday","title":"Noida mein flat. Sirf <mark>₹1</mark> per sq ft."}`. series_cover.cjs does not accept "red"; its "midday" value IS the red (#FF4B3E).
- **Keyword kit: none** (format D ends with a debate question).
- Send test: yes, to the friend looking at an under-construction flat.
- Why it differs from the last 6 reels: none tells the story of a failed developer. UP-RERA (19 Dec) was a new rule and the Patna flat (18 Dec) one buyer's double sale. Different from this morning (plot vs flat).
- Next (follow card only, never voiced): "Every evening · 6 pm", "Tomorrow: Billion Dollar Property #2, ek flat ki ₹13 crore stamp duty".

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | Noida mein flat. Sirf ₹1 per sq ft. | 10 | 8 | 9 | **27 CHOSEN** (sounds impossible; proved by the auditors' report to the Supreme Court) |
| 2 | 46,000 flats book hue. Builder ne banaye nahi. | 8 | 10 | 6 | 24 (8,538 were already in possession, so not fully true) |
| 3 | Peon company ka maalik. Buyers sadak par. | 9 | 8 | 6 | 23 |
| 4 | Poora paisa diya. 15 saal baad bhi wait. | 7 | 10 | 6 | 23 (some buyers still owe balances) |
| 5 | Court builder ki property bechega. Aapke liye. | 7 | 8 | 7 | 22 |

## Facts and sources (verified 19 Dec 2026)
1. **₹1 flats:** forensic auditors told the Supreme Court in January 2019 that flats were booked "on sums as low as Re 1, Rs 5 and Rs 11 per sq ft" in the names of over 500 people, and that 23 companies were in the names of office boys, peons and drivers: Deccan Herald (PTI), 17 Jan 2019 (https://www.deccanherald.com/india/amrapali-flats-booked-meagre-713518.html); Udayavani (https://udayavani.com/english-news/how-amrapali-diverted-home-buyers-money-showing-peons-drivers-as-owners); Zee News (https://zeenews.india.com/companies/posh-amrapali-flats-booked-for-only-re-1-per-sq-ft-auditors-to-supreme-court-2171406.html). This is the auditors' finding, so line 4 must keep "auditors ne bataya".
2. **Scale:** over 46,575 flats booked in 28 projects in Noida and Greater Noida, 2011-12: ThePrint (PTI), 15 Dec 2026 (https://theprint.in/india/sc-directs-pmla-court-to-conclude-trial-in-a-year-in-amrapali-groups-money-laundering-case/3127193/); The News Mill, 16 Nov 2026 (https://thenewsmill.com/2026/11/supreme-court-proposes-attachment-and-auction-of-amrapali-properties-to-recover-funds-for-homebuyers/). 8,538 were already in possession when NBCC came in, so never say "46,000 got nothing".
3. **Money:** ₹5,619.47 crore "siphoned off or diverted" (ThePrint/PTI, 15 Dec 2026; Law Trend, 15 Dec 2026, https://lawtrend.in/supreme-court-orders-day-to-day-trial-in-amrapali-money-laundering-cases-sets-one-year-deadline/). The News Mill says "allegedly" and the criminal trials are pending, so say "aarop hai" and put "Alleged · trial pending" on screen.
4. **23 Jul 2019:** the Supreme Court cancelled the group's RERA registration and told NBCC to finish the projects: LiveLaw (https://www.livelaw.in/top-stories/sc-amrapali-rera-nbcc-noida-146598); Business Standard (https://business-standard.com/article/current-affairs/sc-cancels-amrapali-group-rera-registration-for-cheating-homebuyers-119072301326_1.html).
5. **Handed over:** about 23,700 per NBCC (The Statesman, 26 Oct 2026, https://www.thestatesman.com/uttar-pradesh/end-of-vanvas-possession-begins-at-last-stalled-amrapali-project-phase-i-1503655173.html) or about 22,350 per the buyers' lawyer (Daily Pioneer, 16 Nov 2026, https://dailypioneer.com/law-justice/getting-calls-about-tap-not-working-exasperated-ag-seeks-sc-nod-to-quit-as-court-receiver-in-amrapali-case). Hence "22 se 24 hazaar". Still waiting: about 7,000 (court receiver) to 10,900 (buyers' lawyer), so only "hazaaron".
6. **15 Dec 2026:** the court ordered promoters' and builders' properties attached and auctioned, and the six money-laundering trials finished within a year; next hearing 2 Feb 2027: ThePrint, Law Trend, National Herald (https://www.nationalheraldindia.com/national/end-money-laundering-case-against-amrapali-group-within-a-year-sc).
7. **The check:** RERA s.11(1) makes the promoter update the project page every quarter (rule already verified for kits/TITLE.md).
On-screen source line: "Sources: Supreme Court 2019; PTI 15 Dec 2026; Deccan Herald 2019; The Statesman Oct 2026".
Do NOT state: that anyone is guilty, "scam" or "chor" in our own voice, the National Herald line that all 46,500 are still waiting (it conflicts with the handover counts), or that buyers will get money back.

## Script (Hinglish, 167 words including the 12-word outro, about 64 s at 2.6 words/s)
1. [SPLIT] Noida mein flat. Sirf ₹1 per square foot.
2. [FACE] Asli buyers ke liye nahi. Yeh Amrapali ki kahani hai.
3. [VISUAL] 2011 ke aas-paas, 46 hazaar se zyada flats book hue. Phir projects ruk gaye.
4. [VISUAL] 2019 mein auditors ne Supreme Court ko bataya: 500 se zyada naamon par flats ₹1, ₹5, ₹11 per square foot mein book the.
5. [VISUAL] Aur 23 companies, office boy, peon aur driver ke naam par.
6. [FACE] Aarop hai ki buyers ke ₹5,600 crore kahin aur gaye.
7. [VISUAL] Usi saal court ne RERA registration cancel kiya, aur flats poore karne ka kaam NBCC ko diya.
8. [VISUAL] Ab tak 22 se 24 hazaar ghar mile. Hazaaron log aaj bhi wait kar rahe hain.
9. [VISUAL] Ab 15 December ko court ka order: promoters ki property attach karo, auction karo.
10. [FACE] Sabak? Booking se pehle, RERA site par project ki quarterly progress dekho.
11. [SPLIT] Yeh us dost ko bhejo jo under-construction flat dekh raha hai.
12. [FACE] Adhoora flat sasta mile, toh loge? Comment mein batao.
13. [FACE] TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face time (lines 1, 2, 6, 10 to 13): about 27 s in the full cut, about 24 s in the short cut. Never say Rishi's name. Say "₹1" as "ek rupaya", "46 hazaar" as "chhiyalees hazaar".

## Caption draft
Real Estate Disasters #1: Noida mein flat. Sirf ₹1 per sq ft.

Asli buyers ke liye nahi. 2019 mein auditors ne Supreme Court ko bataya: 500 se zyada naamon par flats ₹1, ₹5 aur ₹11 per sq ft mein book dikhaye gaye.
Case: Amrapali, Noida aur Greater Noida, 46,575 flats.
2019: RERA registration cancel, kaam NBCC ko.
15 Dec 2026: court ne promoters ki property attach aur auction karne ka order diya.

Booking se pehle RERA site par quarterly progress zaroor dekho.
Adhoora flat sasta mile, toh loge? Comment mein batao.

Criminal trials are pending. General information, not legal advice.
Sources: Supreme Court (Jul 2019); PTI via ThePrint (15 Dec 2026); Deccan Herald (Jan 2019); The Statesman (Oct 2026); Daily Pioneer (Nov 2026).
#Amrapali #Noida #RERA #HomeBuyers #TrueYards

## Shot list (real footage and photos at least half the screen time)
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT | Frame 0, bright: a giant blank coin in front of half-built towers; hook big, "₹1" in a red block | 2026-12-20-evening-1 crop A |
| 2 | FACE | Eyebrow "DISASTERS · 01"; "AMRAPALI, NOIDA" | avatar |
| 3 | VISUAL | Unfinished towers; "46,575 FLATS · 2011-12"; tracker lights 2011 | Unsplash 2026-12-20-towers-blue, stock ty1220-e-unfinished-2 |
| 4 | VISUAL | "₹1 · ₹5 · ₹11 PER SQ FT", small "Forensic auditors, Jan 2019" | Unsplash 2026-12-19-rupee (crop to the coins), then evening-1 crop B, code-drawn numbers |
| 5 | VISUAL | 23 small blank company plates fill the frame, "23 COMPANIES" | code-drawn on dark_bg |
| 6 | FACE | "₹5,619 CRORE", small "Alleged · trial pending" | avatar |
| 7 | VISUAL | Gavel, then "RERA REGISTRATION: CANCELLED", "NBCC"; tracker lights 2019 | real clip ty1218b-gavel-1, then code-drawn card in the web_frames style (no real logo) |
| 8 | VISUAL | Finished and bare towers side by side; "22,000 TO 24,000 HANDED OVER · THOUSANDS WAITING" | 2026-12-20-evening-2, stock ty1218c-bricks-3 and ty1220-e-unfinished-1 |
| 9 | VISUAL | "15 DEC 2026 · ATTACH + AUCTION"; tracker lights 2026 | stock ty1220-e-crane-1 with code-drawn stamp |
| 10 | FACE | "RERA SITE > QUARTERLY PROGRESS" | avatar, small web_frames inset labelled "Illustration" |
| 11 | SPLIT | Top: real unfinished towers | Unsplash 2026-12-20-towers-bright |
| 12 | FACE | "LOGE / NAHI" as two red blocks | avatar |
| 13 | FACE | Follow card: "Every evening · 6 pm", "Tomorrow: Billion Dollar Property #2" | card |
All towers shown are generic: put a small "Representative footage" label on them, and never caption one as an Amrapali building.

## Images (batch prep-2026-12-20)
- 2026-12-20-evening-1: giant blank coin before half-built towers (crops: A full, B coin, C towers)
- 2026-12-20-evening-2: aerial, finished towers left, bare towers right (crops: A full, B finished, C bare)

## Real photos and stock video (planner looked at a frame of each ty1220 clip)
- Photos, fetch/2026-12-20.txt (Unsplash licence): 2026-12-20-towers-bright (nZz9i0YxEQw, Parth Savani), 2026-12-20-towers-blue (7nR3jEsfR8k, Parth Savani, building under construction, blue sky), 2026-12-20-scaffold (j_s6c2Bx4rI, Abhinav Anand, spare). The planner has not viewed these; check that no builder name or board shows. 2026-12-19-rupee is already in library/stock.
- USE (Pixabay Content License): ty1220-e-unfinished-2 (bare concrete blocks, aerial, the best fit, https://pixabay.com/videos/id-50042/), ty1220-e-unfinished-1 (man on an unfinished roof, https://pixabay.com/videos/id-50044/), ty1218c-bricks-3 (https://pixabay.com/videos/id-50043/), ty1220-e-crane-1 (tower under a crane, bright sky, https://pixabay.com/videos/id-206315/), ty1218b-gavel-1 (https://pixabay.com/videos/id-162047/). They are not filmed in India: no place label, and crop the sea out of crane-1.
- DO NOT USE: ty1220-e-coins-1 (euro coins), ty1220-e-coins-2 (dollars), ty1220-e-files-1 and -2 (hands typing), ty1220-e-crane-2 (Belgrade skyline), ty1220-e-unfinished-3 (looks like a car park).
