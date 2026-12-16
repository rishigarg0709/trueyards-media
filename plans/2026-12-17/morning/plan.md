> BATCH CHECK FIRST: jobs/prep-2026-12-17.json was pushed 16 Dec 17:01 UTC; the cloud-media and fetch-images runs were still in progress at 17:08 UTC, so submission of batch prep-2026-12-17 and the Unsplash downloads (library/stock/2026-12-17-*) were not yet confirmed. Before building, check batches/done/prep-2026-12-17.json or library/media for 2026-12-17-morning-*; if missing, generate this slot's images the normal way. Stock video (library/stockvideo/ty1217-*) is downloaded (25 clips, credits in stock/results/ty1217.json).

# 2026-12-17 morning (Thu 08:30 IST, avatar face reel, yellow cover): Property Mythbusters #1

Written by the nightly planner on 16 Dec 2026, about 22:45 IST. D128 applies (first D128 day): Hinglish, Rishi's cloned voice, explainer world look, format A with a keyword kit.

- Series and episode: **Property Mythbusters #1** (new series, starts at #1; Thursday morning per D127).
- Topic: Myth "registry ho gayi, matlab sab kaam khatam". Fact: the registered sale deed gives ownership, but the government record (tehsil land record or municipal property tax record) moves to the buyer only through a separate step, mutation (dakhil kharij in UP). And the reverse myth is wrong too: mutation alone is not proof of ownership (Supreme Court, 6 Sep 2021).
- **Format: A** (buyer trap + law + keyword kit), about 52 s.
- **Topic filter:** money pain (tax demands keep coming in the old owner's name, questions at resale and loan time), proof on screen (UP Revenue Code 2006 s. 34, UP mutation order of July 2025, Supreme Court order of 6 Sep 2021), debate (people argue "registry hi ownership hai"). Passes 3.
- Story type: myth vs record (rule reveal with a document on screen). Answers a recurring buyer question ("registry ke baad kya?"); the "registry isn't ownership" angle was a 354K breakout for the closest role model (learnings/scans/2026-12-16-inspiration-deep-dive.md), told here honestly.
- **Look:** explainer world (reels/_explainer), accent **YELLOW #FFD23F**. Frame 0 bright real footage with the hook on it (D1, YAVG of first 2 s at least 90).
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, settings from brand/rishi/VOICE.md), Hinglish text. Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183 (face lines only).
- **Cover:** `series_cover.cjs` spec `{"series":"myth","ep":1,"slot_colour":"morning","title":"Registry ho gayi. Record mein maalik <mark>seller</mark>."}`.
- **Keyword kit: MUTATION** (kits/MUTATION.pdf, source kits/MUTATION.md, made tonight).
- Send test: yes, to anyone whose registry happened this year; family groups where someone just bought a plot or flat.
- Why it differs from the last 6 reels: the last 6 were circle-rate cost (news), Jewar land prices, Bengaluru bus stand, Kolkata trams, plot vs flat, Antilia; none is about who the government record shows as owner after purchase. Different from today's evening (a record luxury deal).
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Next: Property Mythbusters #2, kya property ke daam kabhi girte hain?" (queue line "Prices never come down").

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | Registry ho gayi. Record mein maalik abhi bhi seller. | 9 | 9 | 9 | **27 CHOSEN** (true until mutation is done; the reel proves it with s. 34 and the 45-day rule) |
| 2 | Aapka property tax bill ab bhi seller ke naam? | 7 | 8 | 9 | 24 |
| 3 | Myth: registry ho gayi, kaam khatam. | 5 | 7 | 10 | 22 (plain restatement) |
| 4 | Registry ke baad ek kaam, warna record purana. | 6 | 7 | 9 | 22 |
| 5 | Supreme Court: yeh entry ownership ka saboot nahi. | 7 | 6 | 10 | 23 (strong as the twist, not the open) |

## Facts and sources (verified 16 Dec 2026, 2 sources each)
1. Mutation (dakhil kharij) records the transfer in the land revenue record so the authority can fix tax liability; a buyer has to start it to get the property listed in his name. Free Press Journal 10 Sep 2021 (https://www.freepressjournal.in/india/fpj-legal-as-supreme-court-rules-mutation-entry-only-for-collecting-land-revenue-know-all-about-it-here); Housing.com (https://housing.com/news/what-is-mutation-of-property-and-why-is-it-important/: it lets the local authority "fix property tax liability, utility charges etc.").
2. Without mutation "tax demands may continue to be generated in the previous owner's name", and it can create issues with "future resale, loan approvals, and ownership verification": L&T Finance (https://www.ltfinance.com/blog/home-loan/what-is-property-mutation); Housing.com (resale and utility bills, same URL as above).
3. UP Revenue Code 2006, s. 34(1): every person obtaining possession of land by transfer "shall report such transfer ... to the Tahsildar"; s. 34(2) lets the state fix a fee for the entry. courtbook.in (https://courtbook.in/search/section/section-34-duty-to-report-in-cases-of-transfer-66829fc128263b967f096b95); India Code PDF of the Code (https://www.indiacode.nic.in/bitstream/123456789/17001/1/revcodeenglish.pdf).
4. UP government order, July 2025: undisputed mutation to be completed within 45 days, disputed within 90 days, DMs and Commissioners accountable. Free Press Journal 23 Jul 2025 (https://www.freepressjournal.in/india/up-govt-sets-45-day-deadline-for-land-mutation-in-non-disputed-cases); the420.in (https://the420.in/up-land-mutation-45-day-deadline-dakhil-kharij-disposal-dm-accountability/). FPJ says 45 days "of registration", the420 "of filing": on screen say only "45 din mein (UP, July 2025 order)".
5. Supreme Court, Jitendra Singh v State of MP, order of 6 Sep 2021: "mutation entry does not confer any right, title or interest"; it is "only for the fiscal purpose". SC PDF (https://main.sci.gov.in/supremecourt/2021/17825/17825_2021_43_17_29827_Order_06-Sep-2021.pdf); Free Press Journal 10 Sep 2021 (above); Bar and Bench 1 Feb 2019 on an earlier SC ruling to the same effect (https://www.barandbench.com/news/mutation-entry-in-revenue-records-does-not-create-or-extinguish-title-supreme-court).
Do NOT state: a penalty amount for delay (sources disagree or are vague), that every state auto-updates or never does (it varies), any fee figure on screen.
On-screen source line: "Sources: UP Revenue Code 2006 s.34; UP order Jul 2025 (FPJ); Supreme Court 6 Sep 2021".

## Script (Hinglish, about 135 words, about 52 s at 2.6 words/s)
1. [SPLIT] Registry ho gayi. Record mein maalik abhi bhi seller.
2. [VISUAL] Property Mythbusters number one. Myth: registry ho gayi, matlab sab kaam khatam.
3. [FACE] Sach yeh hai: registry se ownership aapki ho jaati hai. Lekin tehsil ya nagar nigam ka record apne aap update ho, zaroori nahi.
4. [VISUAL] Uske liye alag step hai: mutation. UP mein ise dakhil kharij kehte hain.
5. [SPLIT] Mutation nahi karaya, toh property tax ki demand purane owner ke naam banti reh sakti hai. Aur bechte waqt ya loan lete waqt sawaal uthte hain.
6. [VISUAL] UP Revenue Code, section 34: transfer se zameen lene wale ko Tehsildar ko report karna hota hai. July 2025 ke order se, bina vivaad wala mutation 45 din mein.
7. [FACE] Aur ulta myth bhi galat hai. Supreme Court, 2021: mutation sirf tax ka record hai, ownership ka saboot nahi. Dono papers sambhaal ke rakho.
8. [SPLIT] Yeh video us dost ko bhejo jiski registry abhi hui hai.
9. [FACE] Comment MUTATION, main aapko checklist bhej dunga.
10. [FACE] TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face time (FACE + SPLIT lines 1, 3, 5, 7, 8, 9, 10): about 33 s of audio, above the 15 to 25 s target, so cut line 3 and line 7 to SPLIT with the visual on top if HeyGen credits are tight (keeps the switching rule). Never say Rishi's name.

## Caption draft
Property Mythbusters #1: Registry ho gayi. Record mein maalik abhi bhi seller.

Registry se ownership aapki hoti hai, par tehsil ya nagar nigam ka record mutation (dakhil kharij) se badalta hai.
UP Revenue Code 2006, s.34: transfer ki report Tehsildar ko. UP order, July 2025: bina vivaad mutation 45 din mein.
Supreme Court, 6 Sep 2021: mutation sirf tax record hai, ownership ka saboot nahi. Dono papers sambhaal ke rakho.

Comment MUTATION aur checklist DM mein paayein.
Yeh us dost ko bhejo jiski registry abhi hui hai.

General information, not legal advice. Rules differ by state.
Sources: UP Revenue Code 2006; Free Press Journal (23 Jul 2025, 10 Sep 2021); Supreme Court order 6 Sep 2021.
#PropertyMyths #Registry #Mutation #RealEstateIndia #TrueYards

## Shot list (avatar reel; SPLIT = 1080x960 top-half visual; real footage at least half the screen time)
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT | Frame 0: bright real footage of a busy Indian street with houses, hook in big type, "seller" in a yellow block; then cut to a sale deed with a stamp | Pixabay stock (stock/requests/ty1217.json prefix ty1217-m-street); then 2026-12-17-morning-2 crop A |
| 2 | VISUAL | Eyebrow "01 / 04 · MYTH"; myth line struck through | real stock video: hands signing documents (prefix ty1217-m-sign) |
| 3 | FACE | Face, captions at chest height | avatar |
| 4 | VISUAL | Recreated record screen: "Khatauni / record of rights: Owner = SELLER" flips to "BUYER" after a "MUTATION" stamp | explainer.py web_frames(site="upbhulekh.gov.in", title="RECORD OF RIGHTS", query="Khasra no. ...", result="Owner: SELLER → BUYER", accent="yellow") over 2026-12-17-morning-1 crop B |
| 5 | SPLIT | Top: a property tax bill with the old owner's name highlighted (generic, no real names) | 2026-12-17-morning-2 crop B |
| 6 | VISUAL | Document card "UP Revenue Code 2006 · Section 34" with the key line highlighted; then "45 DIN" counter; tracker panel on the right: 1 Registry ✓ 2 Mutation 3 Record check | code-drawn (explainer.py tracker + document card) over real stock footage of a government office corridor (prefix ty1217-m-office) |
| 7 | FACE | Face; "SUPREME COURT · 6 SEP 2021" eyebrow | avatar |
| 8 | SPLIT | Top: family receiving keys / moving boxes (stock, no close faces) | Pixabay (prefix ty1217-m-keys) |
| 9 | FACE | Face; big "MUTATION" in a yellow block | avatar |
| 10 | FACE | Follow card: "Every morning · 8:30 am", "Next: Property Mythbusters #2" | card |

## Images (batch prep-2026-12-17)
- 2026-12-17-morning-1: bright tehsil record room with stacked bound land registers and files (crops: A wide room, B shelf of registers, C single open register, no readable text)
- 2026-12-17-morning-2: hero, desk with a stamped sale deed and a property tax bill side by side, bright window light (crops: A deed with stamp, B tax bill, C both)

## Real photos and stock video
- Stock video: stock/requests/ty1217.json (Pixabay, Pixabay Content License): prefixes ty1217-m-street, ty1217-m-sign, ty1217-m-office, ty1217-m-keys. The build run logs each page URL from stock/results/ty1217.json.
