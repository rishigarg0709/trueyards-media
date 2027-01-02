> BLOCKERS FIRST (planner, 2 Jan 2027 22:25 IST): (1) GitHub Actions still refuses every job in this repo (billing lock, latest refusal 10:54 UTC 2 Jan on events, run 53287410835; NeedsRishi N143 Open), so cloud-media, fetch-images, stock-search, batch and the publish workflows cannot run; (2) ElevenLabs refused every voice take from 17 Dec to 27 Dec (N133 Open); (3) NEW: HeyGen shows the Free plan since the 30 Dec renewal did not go through (N145 Open), so no avatar can be rendered. Push the voice job; if Actions or the voice is refused, follow D5: say so in the run report and Activity row, use no other voice, leave this plan ready for a rerun.
> NO NEW IMAGES (planner, 2 Jan): no batch prep-2027-01-03 was ordered. Everything needed is already in library/ or the build folder, and a batch could not run while N143 is open.
> RE-POST WINNERS (D128 point 6): not used. No media csv newer than 27 Dec can be pulled (N143) and a remake needs a new render, so the weekend slots go to built, never-published episodes.
> AVATAR (N145): HeyGen is on the Free plan, so plan this reel FACELESS: treat every [FACE] line as [VISUAL] and every [SPLIT] line as a full-frame visual (top-half visual scaled to full frame), same Rishi clone voice. If N145 is done before 07:00, use the avatar as written.

# 2027-01-03 morning (Sun 08:30 IST, YELLOW accent): Property Mythbusters #2 (D127 Sunday best-of fallback)

D127 Sunday morning is the remake of the week's reel with the most follows per 1,000 reach. No reel was published from 27 Dec to 2 Jan (N133, N143), so there is nothing to remake; as on Sun 27 Dec, the fallback is the oldest planned, never-published morning episode that fits Sunday. Carried over from plans/2026-12-31/morning (itself from 27 and 24 Dec). **Full plan, hooks with scores, sources, two-voice script with [SPLIT]/[FACE]/[VISUAL] marks, caption and shot list: plans/2026-12-24/morning/plan.md.** Where it differs from these notes, these notes win. No build folder exists; voice jobs are not in jobs/: write them from that script as jobs/2027-01-03-morning-vo-rishi.json and jobs/2027-01-03-morning-vo-jessa.json (take names 2027-01-03-morning-vo-*).

- Series and episode: **Property Mythbusters #2** (log.md has no published #2; Thursday 7 Jan then takes #3, nominee is not the owner). Topic: the bank cannot charge you for closing or part-paying a floating-rate home loan early (RBI (Pre-payment Charges on Loans) Directions 2025, for loans sanctioned or renewed from 1 Jan 2026; fixed-rate only if disclosed).
- **Format: B** (two-voice verdict list), 79 words, about 30 s.
- **Topic filter:** money pain, proof on screen (RBI Directions), debate. Passes 3.
- Story type: myth vs rule book, rapid verdict columns.
- **Chosen hook (frame 0): "Home loan jaldi band karo. Charge: zero."** (25/30; other 4 in the 24 Dec plan).
- **Look: explainer world (reels/_explainer)**, accent **YELLOW #FFD23F**, "slot_colour": "morning". Cover: {"series":"myth","ep":2,"slot_colour":"morning","title":"Home loan jaldi band karo. Charge: <mark>zero</mark>."}
- **Voices:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L) answers; "Jessa" asks. Voiced outro: "TrueYards ko follow karo, real estate ki aisi aur baatein ke liye." Faceless per N145 note above.
- **Keyword kit: none** (ends "Aapke bank ne kabhi ye charge maanga? Comment mein batao.").
- Send test: yes, to the friend paying a home loan.
- Why it differs from the last 6 planned reels (Property Battle #2 Gurgaon vs Noida, Property Math #1 down payment, Hidden Maps #17 Oval Maidan, Property News insurance bundling, Scam Alert #2 double sale, Billion Dollar Property #2 Camellias): the only one about leaving a loan early; differs from tonight's evening (Amrapali collapse) and midday (Mumbai reclamation).
- Facts: verified 23 Dec with 2+ sources, rechecked 30 Dec; unchanged.
- Next (follow card only, never voiced): "Every morning · 8:30 am", "Kal: Scam Alert #2, ₹42 lakh diye, flat mein koi aur" (Mon 4 Jan, drafts/2026-12-18-scam-alert-2).
- Caption: line 1 "Property Mythbusters #2: Home loan jaldi band karo. Charge: zero.", source line (RBI Pre-payment Charges Directions 2025), "General information, not financial or legal advice.", at most 5 hashtags, no AI line.
- Shots: the 24 Dec shot list; Pixabay clips library/stockvideo/ty1224-m-* (Pixabay Content Licence).

## Images (batch prep-2027-01-03)
None new. Uses library/media/2026-12-24-morning-1 and -2 (batch prep-2026-12-24, if present; else the Pixabay clips and explainer.py charts from the 24 Dec shot list).
