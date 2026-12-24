> RUN 24 Dec 07:22 IST: ElevenLabs refused all takes again (two tries, HTTP 401 payment_required, N133 Open). Not built, not published. Plan kept ready for a rerun; voice jobs already in jobs/2026-12-24-morning-vo*.json (rename takes for a rerun).
> VOICE CHECK FIRST: ElevenLabs has refused every take since 17 Dec 16:56 IST (HTTP 401 payment_required, unpaid invoice, NeedsRishi N133 still Open at 23 Dec 22:15 IST; refused again on all three 23 Dec slots). Push the voice jobs (Rishi clone and Jessa); if they are refused, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> BATCH NOT YET CONFIRMED (planner, 23 Dec about 22:36 IST): jobs/prep-2026-12-24.json was pushed at 22:31 IST and no batches/pending/prep-2026-12-24.json had appeared after about 4 minutes (last night's batch also landed later). Before building, check batches/pending or batches/done for prep-2026-12-24 and library/media/2026-12-24-morning-*; if missing, generate the 2 images the normal way.
> STOCK DONE: stock-search finished; 10 Pixabay clips saved to library/stockvideo/ty1224-m-* (keys, towers, money, building, home; page URLs in stock/results/ty1224.json). Look at each before use; no readable bank name or logo.
> BATCH: 2 images ordered in jobs/prep-2026-12-24.json (batch prep-2026-12-24) and stock video in stock/requests/ty1224.json. Before building, check batches/pending or batches/done for prep-2026-12-24 and library/media/2026-12-24-morning-*; if missing, generate the 2 images the normal way from the prompts in that job file (git history). No fetch/2026-12-24.txt photo list tonight: no real place photo is needed, real footage comes from the Pixabay request.

# 2026-12-24 morning (Thu 08:30 IST, avatar face reel, YELLOW accent): Property Mythbusters #2

Written by the nightly planner on 23 Dec 2026. D128 applies (Hinglish, Rishi's cloned voice, explainer world). D127 Thursday morning.

- Series and episode: **Property Mythbusters #2** (#1 was the mutation myth, 17 Dec, keyword MUTATION).
- Why this topic: the 23 Dec plan's follow card promised it ("Kal: Property Mythbusters #2, loan jaldi band karo, charge zero?"), and it is the queue's top Mythbusters item (ranked 19 Dec, format B).
- Topic: Myth: the bank can charge you for closing or part-paying a home loan early. Fact: on floating-rate loans to individuals for non-business use, RBI's Pre-payment Charges on Loans Directions 2025 bar any pre-payment charge (full or part, any source of money, no lock-in) for loans sanctioned or renewed from 1 Jan 2026, at banks, co-operative banks and NBFCs; banks were already barred on such loans under the earlier rules. Fixed-rate loans can carry a charge as per the lender's policy, only if disclosed in the sanction letter and loan agreement.
- **Format: B** (two-voice rapid verdict list), 47-word body, about 18 s, plus the send line, question and outro, about 30 s in all (the week's format B; Property Battle #2 is still unpublished).
- **Topic filter:** money pain (a foreclosure charge on a big loan balance), proof on screen (RBI Directions 2 Jul 2025, paras 5, 6 and 9), debate (comments: "mere bank ne toh charge liya tha"). Passes 3.
- Story type: myth vs rule book, rapid verdict columns.
- Names: RBI only (a public regulator). No bank, NBFC or lender named.
- **Look: explainer world (reels/_explainer)**, accent **YELLOW #FFD23F**, "slot_colour": "morning". Tracker on the right: two columns filling up, **ZERO** and **CHARGE HO SAKTA HAI**.
- **Voices:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, VOICE.md settings) answers; **"Jessa"** asks the questions, off screen. Separate voice jobs, joined. Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183, FACE and SPLIT lines only.
- **Cover:** `{"series":"myth","ep":2,"slot_colour":"morning","title":"Home loan jaldi band karo. Charge: <mark>zero</mark>."}`
- **Keyword kit: none** (format B ends with one debate question).
- Send test: yes, to the friend paying a home loan.
- Why it differs from the last 6 reels in log.md (Infrastructure Effect #2 TOD zoning, Real Estate Disasters #1 Amrapali, Hidden Maps #17 Oval Maidan, Property Math #1 down payment, Property Battle #2 Gurgaon vs Noida, Billion Dollar Property #2 Camellias): the only one about getting out of a loan early; tonight's evening is a record deal, the midday a map story.
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Next Thursday: Property Mythbusters #3, nominee ho, maalik nahi?" (Thu 31 Dec; facts already checked tonight: Shakti Yezdani v Jayanand Salgaonkar, SC 14 Dec 2023; Indrani Wahi v Registrar of Co-operative Societies, SC 2016).

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | Home loan jaldi band karo. Charge: zero. | 8 | 8 | 9 | **25 CHOSEN** (true for floating rate, shown as the frame-0 fine print "FLOATING RATE · RBI RULE"; matches the promise on the 23 Dec follow card) |
| 2 | Loan ka part payment. Penalty: zero rupaye. | 7 | 7 | 9 | 23 |
| 3 | Bank ne foreclosure charge maanga? Shayad galat maanga. | 7 | 8 | 7 | 22 (fixed-rate loans can be charged, so "shayad" weakens it) |
| 4 | Loan jaldi chukaya, toh bank ka fine? | 6 | 7 | 9 | 22 |
| 5 | Ye bank charge 1 January 2026 se band. | 6 | 6 | 8 | 20 (banks were already barred on floating home loans, so it overstates the change) |

## Facts and sources (each from 2 reputable sources; the RBI text governs)
- RBI (Pre-payment Charges on Loans) Directions, 2025, circular RBI/2025-26/64 dated 2 Jul 2025, apply to loans "sanctioned or renewed on or after January 1, 2026" (RBI notification https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12878&Mode=0 para 3; Business Standard 2 Jul 2025; Business Today 4 Jul 2025).
- Lenders covered: commercial banks (not payments banks), co-operative banks, NBFCs and All India Financial Institutions (RBI para 4). On screen say only "banks aur NBFC".
- Floating-rate loans to individuals for non-business purposes, with or without co-borrowers: no pre-payment charge (RBI para 5(i); Business Standard).
- Part or full, "irrespective of the source of funds", "without any minimum lock-in period" (RBI para 5(iii); Business Standard; Business Today). So a balance transfer to another lender is also free.
- Before this, lenders were already not allowed to charge foreclosure or pre-payment penalties on floating-rate term loans to individuals for non-business use (Business Standard 2 Jul 2025; the RBI Annex lists the 2012 and 2014 bank circulars it replaces). Script does not claim the rule is new for banks.
- Fixed-rate and other loans: charges "as per the approved policy" of the lender, based on the amount prepaid (RBI para 6; Business Today).
- No charge unless disclosed in the sanction letter, loan agreement and Key Fact Statement (RBI para 9; Business Today). No charge when the lender itself makes you prepay (RBI para 8). Not voiced.
- Not used: any percentage for fixed-rate charges (the Directions set no cap), any bank name.

## Final voiceover script (Hinglish, 79 words)
1. [SPLIT] RISHI: Home loan jaldi band karo. Charge: zero.
2. [VISUAL] JESSA: Floating rate loan, poora band kiya? RISHI: Zero.
3. [VISUAL] JESSA: Sirf thoda part payment? RISHI: Zero. Koi lock-in bhi nahi.
4. [VISUAL] JESSA: Paisa doosre bank se laaye? RISHI: Phir bhi zero.
5. [VISUAL] JESSA: Aur fixed rate loan? RISHI: Wahan charge lag sakta hai. Sanction letter padho.
6. [SPLIT] RISHI: Ye us dost ko bhejo jo home loan bhar raha hai.
7. [SPLIT] RISHI: Aapke bank ne kabhi ye charge maanga? Comment mein batao.
8. [FACE] RISHI: TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Body lines 1 to 5: 47 words, about 18 s. Face plus split (Rishi lines 1, 6, 7, 8): 39 words, about 15 s. Total about 30 s.
On-screen fine print, lines 2 to 4: "Floating rate · individual · non-business · RBI Directions 2025 (loans sanctioned or renewed from 1 Jan 2026)". Line 5: "Fixed rate: lender ki policy, sanction letter aur agreement mein likha ho tabhi". Source line at the end: "Source: RBI Pre-payment Charges Directions, 2 Jul 2025; Business Standard".

## Caption draft (Instagram)
Property Mythbusters #2: Home loan jaldi band karo. Charge: zero.
Floating rate home loan poora band karo ya thoda part payment, RBI ke rule mein pre-payment charge nahi. Koi lock-in nahi, paisa kahin se bhi aaye.
Fixed rate loan alag hai: charge lag sakta hai, par sirf tab jab sanction letter aur loan agreement mein likha ho.
Aapke bank ne kabhi ye charge maanga? Comment mein batao.
Source: RBI (Pre-payment Charges on Loans) Directions, 2 Jul 2025, for loans sanctioned or renewed from 1 Jan 2026; Business Standard.
General information, not financial or legal advice.
#HomeLoan #RBI #EMI #PropertyMythbusters #RealEstateIndia

## Shot list (real footage first; at least half the screen time real)
Stock video: stock/requests/ty1224.json (Pixabay Content License; page URLs land in stock/results/ty1224.json; look at each clip, no faces as the subject, no bank logo or name readable).
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT top (1080x960 crop) | Bright house keys on loan papers by a sunny window, hook big at frame 0 ("Home loan jaldi band karo. Charge: <ZERO>.", ZERO on the yellow block), fine print "FLOATING RATE · RBI RULE" | Gemini 2026-12-24-morning-1 crop A, slow push in; if a Pixabay ty1224-m-keys clip is brighter (YAVG 90+ in the first 2 s), use it instead |
| 2 | VISUAL | Bright apartment towers at morning, then the two verdict columns slide in; "FLOATING, POORA BAND" drops into ZERO with a tick | Pixabay ty1224-m-towers-1; tracker panel (explainer.py tracker, two columns) |
| 3 | VISUAL | Coins or notes counted on a table, "PART PAYMENT" drops into ZERO, sub-label "NO LOCK-IN" | Pixabay ty1224-m-money-1; tracker |
| 4 | VISUAL | Generic glass office or bank-like building exterior (no name, no logo), "DOOSRA BANK" drops into ZERO | Pixabay ty1224-m-building-1; tracker |
| 5 | VISUAL | Recreated document screen "SANCTION LETTER" with the line "Pre-payment charges: ___" highlighted, "FIXED RATE" drops into CHARGE HO SAKTA HAI | explainer.py web_frames (site "Sanction Letter", title "LOAN TERMS", result "Pre-payment charges", note "Fixed rate: as per policy"); Gemini 2026-12-24-morning-1 crop B (papers) behind |
| 6 | SPLIT top | Family home exterior, bright, no people as subject | Pixabay ty1224-m-home-1 or Gemini 2026-12-24-morning-2 crop A |
| 7 | SPLIT top | Final scoreboard: ZERO 3, CHARGE HO SAKTA HAI 1, with the source line | tracker, explainer.py |
| 8 | FACE | Avatar, animated follow card | HeyGen, reels/_outro |
Real footage share: lines 2, 3, 4, 6 plus the frame-0 photo, about 60% of the 30 s. Gemini stills: 2 (cap 3). Code-drawn: tracker columns, web_frames, captions, eyebrow.

## Images (batch prep-2026-12-24)
- 2026-12-24-morning-1: a set of new house keys on a keyring resting on a neat stack of printed loan papers and a pen, on a wooden table by a bright sunny window. Crops: A keys close (frame 0, SPLIT top), B papers only (line 5 background), C wide table and window.
- 2026-12-24-morning-2: bright exterior of a modern Indian residential society, mid-rise towers with balconies and a green lawn, clear morning sky. Crops: A one tower and lawn (line 6), B balconies close, C wide.
