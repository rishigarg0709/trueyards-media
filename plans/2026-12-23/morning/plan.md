> RUN 23 DEC 08:05 IST: NOT PUBLISHED. ElevenLabs refused all 4 takes (07:37 and 07:52 IST, HTTP 401 payment_required, N133). Images (library/media/2026-12-23-morning-1, -2) and stock clips are in place; nothing else built. To rerun: push the voice text in jobs/ (copy from git history of jobs/2026-12-23-morning-vo.json, rename the takes) and build from this plan.
> VOICE CHECK FIRST: ElevenLabs has refused every take since 17 Dec 16:56 IST (HTTP 401 payment_required, unpaid invoice, NeedsRishi N133 still Open at 22 Dec 22:15 IST). Push the voice job; if it is refused, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> BATCH NOT YET CONFIRMED (planner, 22 Dec about 22:32 IST): jobs/prep-2026-12-23.json was pushed at 22:25 IST and its cloud-media run was still in progress after 5 minutes. Before building, check batches/pending or batches/done for prep-2026-12-23 and library/media/2026-12-23-morning-*; if missing, generate the 2 images the normal way from that job file.
> STOCK DONE: stock-search finished; 14 Pixabay clips saved to library/stockvideo/ty1223-m-* (train 15954, 205346; highway 8698, 151876; crane 206315, 52890; towers 86719, 86717; traffic 84224, 23712; platform 3608, 1003; suburb 168801, 33555; pages https://pixabay.com/videos/id-<id>/). Look at each before use.
> BATCH: 2 images ordered in jobs/prep-2026-12-23.json (batch prep-2026-12-23) and stock video in stock/requests/ty1223.json. Check batches/pending or batches/done for prep-2026-12-23 and library/media/2026-12-23-morning-*; if missing, generate them the normal way from the prompts below. No fetch/2026-12-23.txt photo list tonight (no suitable licensed Namo Bharat photo found); real footage comes from the Pixabay request.

# 2026-12-23 morning (Wed 08:30 IST, avatar face reel, YELLOW accent): Infrastructure Effect #2

Written by the nightly planner on 22 Dec 2026. D128 applies (Hinglish, Rishi's cloned voice, explainer world). D127 Wednesday morning.

- Series and episode: **Infrastructure Effect #2** (#1 was Jewar airport, 16 Dec).
- Topic: Delhi to Meerut by Namo Bharat (full 82 km corridor opened 22 Feb 2026): the time it saves, the real change it brought (UP's 2022 TOD policy lets land within 1.5 km of the rapid rail go mixed use at FAR up to 5 against a base of 1.5), and the one thing it cannot promise, the price of a plot near a station. No price forecast.
- **Format: D** ("kyun" explainer), 175 words, about 67 s at 2.6 words a second (60 to 150 s band; aim for the 1.05x take, about 64 s).
- **Topic filter:** money pain ("station se 5 minute" plot ads; zoning decides what gets built next to you), proof on screen (UP TOD policy 2022, base FAR 1.5 vs up to 5; NCRTC travel time), aspiration (under an hour to Delhi), debate (tower near the station or a quiet plot far away). Passes 4.
- Story type: a public project explained through one hidden rule change (zoning), map-led, built / planned / promised tracker.
- Names: Namo Bharat, NCRTC, UP government, GDA, Ghaziabad, Meerut (public projects, places and agencies). No developer, project or person named; no prices.
- **Look: explainer world (reels/_explainer)**, accent **YELLOW #FFD23F**, "slot_colour": "morning". Tracker on the right (Infrastructure Effect): BUILT (82 km, 58 min) / RULE CHANGED (TOD zone, FAR 5) / NOT PROMISED (plot price).
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, VOICE.md settings). Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183, FACE and SPLIT lines only.
- **Cover:** `{"series":"infra","ep":2,"slot_colour":"morning","title":"Station ke paas, <mark>teen guna</mark> badi building."}`
- **Keyword kit: none** (format D ends with a debate question).
- Send test: yes, to the friend house-hunting in Ghaziabad or Meerut, or commuting from there.
- Why it differs from the last 6 reels in log.md (Property Math salary, Oval Maidan, Gurgaon vs Noida, Camellias penthouse, double-sold flat, Amrapali): the only one about how a transit line rewrites zoning; different from tonight's failed-developer story.
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Kal: Property Mythbusters #2, loan jaldi band karo, charge zero?" (Thu 24 Dec).

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | Station ke paas, ab teen guna badi building. | 9 | 8 | 9 | **26 CHOSEN** (FAR 1.5 to up to 5 = 3.3x; proved on screen with the policy numbers) |
| 2 | Is train ne zameen ka rule badal diya. | 8 | 7 | 9 | 24 |
| 3 | Delhi se Meerut 58 minute. Asli khel zameen ka. | 6 | 7 | 9 | 22 |
| 4 | "Station se 5 minute" wala plot? Pehle ye dekho. | 6 | 8 | 9 | 23 |
| 5 | Ek train ne 82 km ka naksha badal diya. | 7 | 6 | 8 | 21 |

## Facts and sources (each from 2 reputable sources)
- Full corridor opened 22 Feb 2026, 82 km: Railway Gazette International (26 Feb 2026), Outlook Traveller, Construction World (17 Nov 2026), ThePrint/PTI (23 Feb 2026).
- Delhi (Sarai Kale Khan) to Modipuram about 58 min (Railway Gazette: 54 min to Begumpul, 58 min to Modipuram; Outlook: 55 to 58 min). Say "lagbhag 58 minute".
- By road: "more than 2 h by road during peak hours" (Railway Gazette); "around 90 minutes by road, depending on traffic" (Outlook). Say "peak mein do ghante tak".
- UP TOD policy, September 2022: influence zone 1.5 km on either side of the RRTS (RP Realty Plus 7 Sep 2022; Construction World 30 Nov 2022; Metro Rail News 6 Sep 2022 says 1.5 km radius of stations, so on screen write "rapid rail ke 1.5 km tak").
- Base FAR 1.5 (RP Realty Plus; Construction World). TOD FAR up to 5 in undeveloped areas, 3.5 (RP Realty Plus) or 3 to 4 (Metro Rail News) in developed areas. Script says only "5 tak", which both agree on. Construction World's "33 to 50% of base" line conflicts; not used.
- Land use changes to residential, commercial and mixed (RP Realty Plus; Metro Rail News; Construction World).
- TOD zones in the Ghaziabad and Meerut master plans: GDA board approval for Master Plan 2031 (Construction World, Nov 2022); MoHUA Lok Sabha reply 6 Aug 2026 (SquareYards, 12 Aug 2026). On screen: "Ghaziabad, Meerut master plan" only.
- Not used (single source or unreconciled): station count, fares, ridership, parking charges.

## Final voiceover script (Hinglish, 175 words)
1. [SPLIT] Station ke paas, ab teen guna badi building ban sakti hai.
2. [VISUAL] Delhi se Meerut, 82 kilometre. Namo Bharat se lagbhag 58 minute, road se peak mein do ghante tak.
3. [FACE] Par sabse bada badlav train ne nahi, naksha ne kiya.
4. [VISUAL] 2022 mein UP sarkar ne TOD policy laayi: rapid rail ke dono taraf 1.5 kilometre tak ka zone.
5. [VISUAL] Wahan normal FAR 1.5 hota hai. Is zone mein 5 tak.
6. [VISUAL] Matlab utni hi zameen par teen guna se zyada built-up area, aur ghar, dukaan, office ek saath.
7. [FACE] Ab woh baat jo ye train promise nahi kar sakti: aapke plot ka daam.
8. [VISUAL] Ad mein "station se 5 minute" likha ho, toh pehle master plan kholo. Plot TOD zone ke andar hai ya bahar?
9. [VISUAL] Aur yaad rakho: zyada FAR matlab zyada flats, zyada supply, aur sadak par zyada gaadiyan.
10. [SPLIT] Ye us dost ko bhejo jo Ghaziabad ya Meerut mein ghar dekh raha hai.
11. [VISUAL] Aap kya loge: station ke paas tower, ya door shaant plot? Comment mein batao.
12. [FACE] TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face plus split: lines 1, 3, 7, 10, 12 = 58 words, about 22 s. Tell-a-friend fact (D1) lands at line 5 to 6 (about 55% in): FAR 1.5 to 5.
Line 4 caption note: say "dono taraf" but the eyebrow reads "1.5 KM ZONE" so the radius wording difference between sources does not show.

## Caption draft (Instagram)
Infrastructure Effect #2: Station ke paas, ab teen guna badi building.
Delhi se Meerut ab Namo Bharat se lagbhag 58 minute. Par asli badlav naksha mein hua.
UP ki 2022 TOD policy: rapid rail ke 1.5 km tak FAR 1.5 se 5 tak, ghar, dukaan aur office ek saath.
Plot ka daam koi train promise nahi karti. "Station se 5 minute" dekho, toh pehle master plan check karo.
Aap kya loge: station ke paas tower, ya door shaant plot?
Source: Railway Gazette and Outlook Traveller (Feb 2026); UP TOD policy as reported by RP Realty Plus, Metro Rail News and Construction World (2022).
General information, not investment advice.
#NamoBharat #RRTS #Ghaziabad #Meerut #RealEstateIndia

## Shot list (real footage first; at least half the screen time real)
Stock video: stock/requests/ty1223.json (Pixabay Content License; page URLs land in stock/results/ty1223.json; look at each clip, never label a generic clip as Namo Bharat or a named city).
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT top (1080x960 crop) | Bright modern electric train gliding past on an elevated track, hook big at frame 0 ("Station ke paas, ab <TEEN GUNA> badi building.", key words on the yellow block) | Pixabay ty1223-m-train-1 (or -2); fallback Gemini 2026-12-23-morning-1 crop A. First 2 s YAVG 90+. |
| 2 | VISUAL | Dark map, glowing route DELHI · SARAI KALE KHAN to MEERUT · MODIPURAM, "82 KM", two timers "58 MIN" vs "ROAD: 2 HRS PEAK"; cut 1.5 s to highway traffic | explainer.py route_frames (start_label "DELHI", end_label "MEERUT"); Pixabay ty1223-m-highway-1 |
| 3 | FACE | Avatar, chest height captions | HeyGen |
| 4 | VISUAL | Recreated document screen "UP TOD POLICY · 2022" with "1.5 km" highlighted, then the same route map with a yellow 1.5 KM band either side | explainer.py web_frames (site "UP Housing Department", title "TOD POLICY 2022", result "1.5 km influence zone", note "Mixed use: residential, commercial, office"); route_frames plus band overlay |
| 5 | VISUAL | 2.5D plot extruding from a 1.5 FAR block to a 5 FAR block; eyebrow "02 / 03 · RULE CHANGED"; tracker lights RULE CHANGED | explainer.py extrude_frames (floors 5, limit_floor 2, label_a "FAR 1.5", label_b "TOD ZONE: FAR 5") |
| 6 | VISUAL | Low-rise town with a rail viaduct and a few new tall mixed-use towers by a station (crop B pan left to right), then 1.5 s real crane clip | Gemini 2026-12-23-morning-2 crops A and B; Pixabay ty1223-m-crane-1 |
| 7 | FACE | Avatar; tracker NOT PROMISED lights | HeyGen |
| 8 | VISUAL | Code-drawn generic hoarding "STATION SE 5 MINUTE!" (no project name, no logo), whip to a recreated master plan map screen with the TOD band and a pin marked "PLOT?" just outside it | explainer.py web_frames (site "Master Plan 2031", title "LAND USE MAP", query "TOD ZONE", result "Plot: andar ya bahar?") plus overlay |
| 9 | VISUAL | Dense apartment towers, then a traffic jam | Pixabay ty1223-m-towers-1, ty1223-m-traffic-1 |
| 10 | SPLIT top | Train passing a platform, no faces as subject | Pixabay ty1223-m-train-2 or ty1223-m-platform-1 |
| 11 | VISUAL | Two cards fill up: "STATION KE PAAS TOWER" over tower aerial, "DOOR SHAANT PLOT" over green low-rise aerial | Gemini 2026-12-23-morning-1 crop C (towers); Pixabay ty1223-m-suburb-1 |
| 12 | FACE | Avatar, animated follow card | HeyGen, reels/_outro |
Gemini stills: 2 (cap 3). Code-drawn: route_frames, web_frames x2, extrude_frames, tracker, captions, eyebrow.

## Images (batch prep-2026-12-23)
- 2026-12-23-morning-1: bright elevated rapid-rail train on a viaduct with new residential towers behind. Crops: A train close (SPLIT top fallback for frame 0), B wide viaduct and skyline, C towers only (line 11). Generic place, never labelled as a real station.
- 2026-12-23-morning-2: aerial of a low-rise north Indian town beside an elevated rail station, a cluster of new tall mixed-use towers rising near the station. Crops: A station and towers, B pan from low-rise to towers, C low-rise rooftops only.
