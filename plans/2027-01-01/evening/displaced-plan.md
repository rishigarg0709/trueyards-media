> BLOCKERS FIRST (planner, 31 Dec 22:30 IST): (1) GitHub Actions still refuses every job in this repo (latest failures 31 Dec 16:17 UTC on balances, events and batch-poll; NeedsRishi N143 Open), so cloud-media, fetch-images, stock-search and the publish workflows cannot run; (2) ElevenLabs refused every voice take since 17 Dec (N133 Open). Push the voice job; if it is refused or never starts, follow D5: say so in the run report and Activity row, use no other voice, and leave this plan ready for a rerun.
> NO NEW IMAGES (planner, 31 Dec): no batch prep-2027-01-01 was ordered. This reel is already built and needs only the voice and render; every image and clip is in library/ or its build folder, and a batch could not run while N143 is open.

# 2027-01-01 evening (Fri 18:00 IST, avatar face reel per D139, TEAL accent): Built Different #1

Carried over by the nightly planner on 31 Dec 2026 from plans/2026-12-25/evening (itself from 18 Dec; never published: voice refused under N133). Friday evening is Built Different under D127, so this is its natural home, and #1 is still unused (log.md has no published Built Different reel). Build folder: **drafts/2026-12-18-built-different-1** (steps in README.md; dry-run done). Tonight the job and take names in voice-job.json, README.md and the request keys in publish_requests.json were renamed to 2027-01-01-evening, so push them as they are (jobs/2027-01-01-evening-voice.json). Full script, shot list and hook scores: plans/2026-12-18/evening/plan.md.

- Series and episode: **Built Different #1**.
- Topic: India's first 3D-printed post office, Cambridge Layout, Bengaluru: 1,021 sq ft in about 43 days against the usual 6 to 8 months, walls printed layer by layer, reported cost ₹23 to 26 lakh, 30 to 40% below conventional; the minister called it a technology demonstrator, so cheaper homes are not proven yet.
- **Format: D** ("kaise" explainer told like a scene), 127-word cut, about 46 s.
- **Topic filter:** famous anchor (India Post, Bengaluru, public record), proof on screen (1,021 sq ft, 43 days, ₹23 to 26 lakh), aspiration (cheaper future homes), debate (would you live in a printed house?). Passes 4.
- Chosen hook (frame 0): **"43 din mein bani building. Deewarein ek printer ne chhaapi."** Other 4 hooks in the 18 Dec plan (scored there).
- **Names:** India Post and IIT Madras only (public bodies); the construction company is not named in voice, caption or screen.
- **Look: explainer world (reels/_explainer)**, accent **TEAL #28C39D**, cover key different, "slot_colour": "evening". Cover already built. Printer is code-drawn (gfx.py); do not use the ty1218-e-printer-* or ty1218-e-layers-* clips.
- **Voice:** "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L, eleven_v4); HeyGen avatar on FACE and SPLIT lines; faceless (FACELESS=1) only as the D139 fallback. Voiced outro in Hinglish (D128).
- **Keyword kit: none** (format D ends with the debate question "Aap 3D printed ghar mein rahoge? Haan ya na?").
- Send test: yes, to the friend who is getting a house built.
- Why it differs from the last 6 reels in log.md (Camellias stamp duty, Oval Maidan, loan prepayment, Amrapali, TOD zoning, subvention buyers) and from tomorrow's morning (double sale): the only reel about construction technology.
- Facts: verified 17 Dec with at least 2 sources each (list in the 18 Dec plan); not re-researched tonight, nothing in them dates.
- Next (follow card only, never voiced, already in gfx.py): "Every evening · 6 pm", "Next: Built Different #2, Burj Khalifa hawa mein kaise khada hai" (next Built Different evening is Fri 8 Jan).
- Caption: drafts/2026-12-18-built-different-1/caption.txt (line 1 "Built Different #1: 43 din mein bani building. Deewarein ek printer ne chhaapi.", source line, at most 5 hashtags, no AI line).

## Images (batch prep-2027-01-01)
None. No batch ordered tonight.
