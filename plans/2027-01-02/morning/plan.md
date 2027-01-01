> BLOCKERS FIRST (planner, 1 Jan 2027 22:30 IST): (1) GitHub Actions still refuses every job in this repo (latest failure 1 Jan 16:50 UTC on balances; NeedsRishi N143 Open), so cloud-media, fetch-images, stock-search, batch and the publish workflows cannot run; (2) ElevenLabs has refused every voice take since 17 Dec (N133 Open). Push the voice job; if it is refused or never starts, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> NO NEW IMAGES (planner, 1 Jan): no batch prep-2027-01-02 was ordered. This reel is already built and needs only the voice and render; every image and clip is in library/ or its build folder, and a batch could not run while N143 is open.
> RE-POST WINNERS (D128 point 6): not used tonight. Saturday slots go to the built, never-published D127 episodes, which need no new render work once the voice returns.

# 2027-01-02 morning (Sat 08:30 IST, avatar face reel, YELLOW accent): Property Battle #2

Carried over by the nightly planner on 1 Jan 2027 from plans/2026-12-29/morning (itself from 26 and 22 Dec; never published: voice refused under N133, Actions locked under N143). Saturday morning is Property Battle under D127, and #2 is still the next unused number (log.md has no published Property Battle #2). Build folder: **drafts/2026-12-19-property-battle-2** (README.md). Tonight the names in voice-job.json, prep.py, mkcap.py and publish_requests.json were renamed from 2026-12-29-morning to 2027-01-02-morning, so push them as they are (jobs/2027-01-02-morning-voice.json), and the follow card (gfx.py) now says "TUESDAY", since Property Battle #3 is next due Tue 5 Jan. Full plan, script, hooks, sources, caption and shot list: **plans/2026-12-19/morning/plan.md** (as carried in plans/2026-12-22/morning); where it and the build folder differ, the build folder wins; where either differs from these notes, these notes win.

- Series and episode: **Property Battle #2**. Topic: Gurgaon vs Noida in 5 rounds (price level, price growth, rent yield, office demand, direct Delhi metro lines), Noida 3 to 2. Verdict on the stated rounds only, never "buy here".
- **Format: B** (two-voice verdict list: "Rishi clone" ElevenLabs JLgVelptv7yMGhTbvq2L answers, "Jessa" asks).
- **Topic filter:** debate, proof on screen (ANAROCK Q2 2026, JLL Q2 2026, ThePrint Nov 2026), money pain (24% price gap). Passes 3.
- Story type: head-to-head scoreboard with a surprise winner.
- **Chosen hook (frame 0): "Gurgaon 24% mehenga. Phir bhi Noida jeeta."** Other 4 hooks and scores in the 19 Dec plan.
- **Look: explainer world (reels/_explainer)**, accent **YELLOW #FFD23F**, cover key battle, "slot_colour": "morning" (cover already built). Tracker: the running score.
- Voice and avatar: HeyGen avatarId 9f9e0eef7b414086a8f5512bdb673183 for FACE and SPLIT lines only. Voiced outro: "TrueYards ko follow karo, real estate ki aisi aur baatein ke liye."
- **Keyword kit: none** (ends on the debate question "Gurgaon ya Noida? Comment mein batao").
- Send test: yes, to the friend choosing between Gurgaon and Noida.
- Why it differs from the last 6 planned reels (Scam Alert #2 double sale, Hidden Maps #17 Oval Maidan, Property News RBI insurance bundling, Property Mythbusters #2 prepayment, Billion Dollar Property #2 Camellias stamp duty, Real Estate Disasters #1 Amrapali): none compares two cities. Differs from tonight's evening (own money needed for a ₹1 crore flat) and midday (Mumbai reclamation).
- Facts: verified 19 Dec against 2 sources each; not re-researched tonight (quarterly data; nothing newer changes the rounds).
- Cover colours tomorrow: morning yellow, evening teal. Midday is YouTube only and does not count.
- Next (follow card only, never voiced, in gfx.py): "Every morning · 8:30 am", "TUESDAY", "Property Battle #3: Freehold ya leasehold?".
- Caption: drafts/2026-12-19-property-battle-2/caption.txt (line 1 "Property Battle #2: Gurgaon 24% mehenga. Phir bhi Noida jeeta.", source line, at most 5 hashtags, no AI line).

## Images (batch prep-2027-01-02)
None. No batch ordered tonight. Uses library/media/2026-12-19-morning-1 (batch prep-2026-12-19).
