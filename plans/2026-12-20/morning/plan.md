> VOICE CHECK FIRST: ElevenLabs has refused every take since 17 Dec 16:56 IST (HTTP 401 payment_required, unpaid invoice, NeedsRishi N133 Open; last refusal 19 Dec 17:47). Run one short test voice job before building. If it still fails, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> BATCH NOT YET CONFIRMED (planner, 19 Dec about 22:40 IST): jobs/prep-2026-12-20.json (3 images) and fetch/2026-12-20.txt (3 Unsplash photos) were pushed at 22:30 IST (commit 12b4b17) and both workflow runs had started but not finished. Before building, check batches/pending or batches/done for prep-2026-12-20, library/media/2026-12-20-* and library/stock/2026-12-20-*. If the batch failed or is missing, generate this slot's images the normal way from the prompts in that job file; if the photos are missing, re-push the photo list from that commit.
> BACKLOG: built but unpublished: Scam Alert #2 (home: Mon 21 Dec morning), Billion Dollar Property #2 (Mon 21 Dec evening), Property Battle #2 (Tue 22 Dec morning), Property Math #1 (Tue 22 Dec evening), Built Different #1 (Fri 25 Dec evening). One reel per slot. The analytics run asked for Property Battle #2 to go first when the voice returns; this Sunday remix is just as short (format B, Hinglish) and gives the same length test, so Battle #2 keeps Tuesday.

# 2026-12-20 morning (Sun 08:30 IST, avatar face reel, yellow accent): Property Battle #1 REMIX (Best of the week)

Written by the nightly planner on 19 Dec 2026. D128 applies (Hinglish, explainer world) on the D127 Sunday slot.

- Series and episode: **Property Battle #1**, caption label "Remix" (same series and number, D127 Sunday rule).
- Why this reel: of the reels of the last 7 days, Property Battle #1 (15 Dec) has the best follows day, 1.35 per 1,000 reach (1,522 reach, skip 35.8%, hold 31.4%). Per-reel follows are not returned, so this is the account figure for that day. The 14-day remix wait (D3) and the queue's 29 Dec date are for ordinary remixes; the D127 Sunday rule is the exception.
- Topic: plot vs flat, five quick rounds. New hook, new first frame, two voices, half the length, Hinglish.
- **Format: B** (two-voice rapid verdict list), about 21 s of body plus the voiced outro.
- **Topic filter:** debate (every family argues it), money pain (an empty plot earns no rent and gets a smaller loan), proof on screen (dated figures). Passes 3.
- Story type: head to head with a scoreboard.
- Names: no project, developer or person.
- **Look: explainer world (reels/_explainer)**, accent **YELLOW #FFD23F**, "slot_colour": "morning". Tracker on the right: running score "PLOT | FLAT".
- **Voices:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4, VOICE.md settings) answers; **"Jessa"** asks, off screen. Separate voice jobs, then join. Avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183, FACE and SPLIT lines only.
- **Cover:** `{"series":"battle","ep":1,"slot_colour":"morning","title":"Papa bole plot lo. Score bola <mark>flat</mark>."}`.
- **Keyword kit: none** (format B ends with a debate question).
- Send test: yes, to papa, or to the family group.
- Why it differs from the last 6 reels (salary and down payment, UP-RERA order, Gurgaon vs Noida, 3D-printed post office, Mumbai field, double-sold flat): none asks plot or flat. It repeats the 15 Dec question on purpose, as the Sunday remake. Different from this evening (a failed builder).
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Tomorrow: Scam Alert #2, ek flat, do maalik".

## Hooks (5, scored surprise / stakes / truth out of 10)
| # | Hook (frame 0) | Surprise | Stakes | Truth | Total |
|---|---|---|---|---|---|
| 1 | Papa bole plot lo. Score bola flat. | 8 | 9 | 9 | **26 CHOSEN** (personal, starts the family fight; proved by the 3 to 2 score) |
| 2 | Khaali plot ka rent? Zero. Har saal. | 7 | 8 | 9 | 24 |
| 3 | Plot tez badha. Phir bhi flat jeeta. | 8 | 7 | 8 | 23 (too close to the 15 Dec hook) |
| 4 | Bank ko plot utna pasand nahi. | 7 | 7 | 8 | 22 |
| 5 | Plot ya flat? 5 sawaal, 5 jawab. | 4 | 6 | 10 | 20 (plain restatement) |

## Facts and sources
| Round | Winner | Figure on screen | Source |
|---|---|---|---|
| 1 Price growth | Plot | "Plot 7% · Flat 2% a year, 8 cities, since 2015" small "Housing.com research" | https://housing.com/news/buying-plots-yield-better-returns-than-investing-in-apartments-housing-com (read 19 Dec; undated, city figures run to 2021). Second source, checked by the 14 Dec planner, not reopened tonight: Livemint 16 Aug 2024, plots +50 to 70%, flats +20 to 30% in two years |
| 2 Rent | Flat | "KHAALI PLOT: ₹0" | Business Today, 29 Oct 2026: an undeveloped plot generates "no rental income in the meantime" https://www.businesstoday.in/real-estate/story/is-buying-a-plot-better-than-an-apartment-key-factors-homebuyers-should-consider-564551-2026-10-29 |
| 3 Loan size | Flat | "Flat: up to 90% · Plot: about 70 to 80%", small "bank and loan size ke hisaab se" | BankBazaar, updated 17 Jul 2026: home 75 to 90%, plot 75 to 80% https://www.bankbazaar.com/home-loan/plot-loan.html ; Tata Capital: plot capped at 70% https://www.tatacapital.com/blog/loan-for-home/difference-between-a-home-loan-and-a-plot-loan/ |
| 4 Tax | Flat | "Plot loan: ghar banne tak chhoot nahi", small "Rules depend on your tax regime" | same BankBazaar and Tata Capital pages |
| 5 Freedom | Plot | "APNA NAKSHA" | a criterion, not a figure; building rules still apply |

Guardrails: Business Today says its plot and flat figures cannot be compared and that neither proves which gives better returns. So never say "flat is the better investment", never give a forecast, and keep "Sirf in 5 rounds par" on the verdict. Do not voice the growth figures. BankBazaar also says small plots may get up to 90%, so never say "plot par hamesha kam".
On-screen source line: "Sources: Housing.com; Business Today Oct 2026; BankBazaar Jul 2026; Tata Capital".

## Script (Hinglish, 66 words including the 12-word outro, about 25 s at 2.6 words/s)
1. [SPLIT] RISHI: Papa bole plot lo. Score bola flat.
2. [VISUAL] JESSA: Daam kiska tez badha? RISHI: Plot.
3. [VISUAL] JESSA: Rent kaun dega? RISHI: Flat. Khaali plot, zero.
4. [VISUAL] JESSA: Bank zyada loan kis par deta hai? RISHI: Aam taur par, flat.
5. [VISUAL] JESSA: Tax chhoot? RISHI: Flat. Plot par, ghar banne tak nahi.
6. [VISUAL] JESSA: Apna naksha? RISHI: Plot.
7. [FACE] RISHI: Flat teen, plot do.
8. [FACE] RISHI: Yeh papa ko bhejo. Aap kiski side ho?
9. [SPLIT] RISHI: TrueYards ko follow karo, real estate ki aisi aur baatein ke liye.
Face time: lines 1, 7, 8 and 9, about 12 s; do not pad it. Never say Rishi's name.

## Caption draft
Property Battle #1: Papa bole plot lo. Score bola flat. (Remix)

Daam: plot tez badha. Plot.
Rent: khaali plot se ₹0. Flat.
Loan: flat par aam taur par zyada. Flat.
Tax: plot loan par chhoot ghar banne tak nahi. Flat.
Marzi: apna naksha. Plot.

Score sirf in 5 rounds ka hai: flat 3, plot 2. Aap kiski side ho? Comment mein batao.

General information, not investment or tax advice.
Sources: Housing.com research; Business Today (Oct 2026); BankBazaar (Jul 2026); Tata Capital.
#PlotVsFlat #PropertyBattle #HomeBuying #RealEstateIndia #TrueYards

## Shot list (real footage and photos at least half the screen time)
| Line | Layout | Visual | Source |
|---|---|---|---|
| 1 | SPLIT | Frame 0, bright: an empty plot with one chair, a tall flat tower right behind it; hook big, "flat" in a yellow block | 2026-12-20-morning-1 crop A (new first frame) |
| 2 | VISUAL | "01 / 05 · DAAM"; two bars 7% and 2%; score 1 : 0 | stock ty1220-m-plot-3, bars code-drawn with the tracker() helper |
| 3 | VISUAL | "02 / 05 · RENT"; "₹0" lands on the plot; 1 : 1 | 2026-12-20-morning-1 crop B, then stock ty1220-m-tower-1 |
| 4 | VISUAL | "03 / 05 · LOAN"; two fill bars | real clip ty1219-e-calculator-2 (a desk calculator) with code-drawn bars |
| 5 | VISUAL | "04 / 05 · TAX"; a line-drawn house rises on the plot, then the tick appears | explainer.py extrude_frames over morning-1 crop B |
| 6 | VISUAL | "05 / 05 · MARZI"; a house being built | stock ty1218c-workers-1 or ty1218-e-house-1 (bricklaying, by tags) |
| 7 | FACE | Scoreboard "FLAT 3 · PLOT 2", "Sirf in 5 rounds par" | avatar, tracker() |
| 8 | FACE | "PLOT / FLAT" as two yellow blocks | avatar |
| 9 | SPLIT | Top: follow card, "Tomorrow: Scam Alert #2" | card |

## Images (batch prep-2026-12-20)
- 2026-12-20-morning-1: empty walled plot with one chair, flat tower behind (crops: A full, B plot and chair, C tower balconies). Generic place, no location label.
- Already in library/media from 15 Dec: 2026-12-15-morning-2 (plot gate). Do not reuse 2026-12-15-morning-1, it was the first frame of the original.

## Real photos and stock video (Pixabay Content License; planner looked at a frame of each ty1220 clip)
- USE: ty1220-m-plot-3 (housing estate beside open fields, https://pixabay.com/videos/id-168801/), ty1220-m-tower-1 (apartment towers, Medellin, so no place label, https://pixabay.com/videos/id-35932/), ty1219-e-calculator-2 (dim, brighten it, https://pixabay.com/videos/id-3928/), ty1218c-workers-1 (https://pixabay.com/videos/id-116693/), ty1218-e-house-1 (https://pixabay.com/videos/id-133494/). Look at the last two before use.
- DO NOT USE: ty1220-m-build-1 (a Mediterranean stone house), ty1220-m-build-2 (a burnt ruin), ty1220-m-tower-2 (Kyiv), ty1220-m-plot-1 (dark), ty1220-m-plot-2 (sunrise field), ty1216-emptyland-1 (a football pitch).
