> BLOCKERS FIRST (planner, 2 Jan 2027 22:25 IST): (1) GitHub Actions still refuses every job in this repo (billing lock, latest refusal 10:54 UTC 2 Jan on events, run 53287410835; NeedsRishi N143 Open), so cloud-media, fetch-images, stock-search, batch and the publish workflows cannot run; (2) ElevenLabs refused every voice take from 17 Dec to 27 Dec (N133 Open); (3) NEW: HeyGen shows the Free plan since the 30 Dec renewal did not go through (N145 Open), so no avatar can be rendered. Push the voice job; if Actions or the voice is refused, follow D5: say so in the run report and Activity row, use no other voice, leave this plan ready for a rerun.
> NO NEW IMAGES (planner, 2 Jan): no batch prep-2027-01-03 was ordered. Everything needed is already in library/ or the build folder, and a batch could not run while N143 is open.
> RE-POST WINNERS (D128 point 6): not used. No media csv newer than 27 Dec can be pulled (N143) and a remake needs a new render, so the weekend slots go to built, never-published episodes.
> AVATAR (N145): HeyGen is on the Free plan, so use the D139 faceless fallback: the build's faceless dry render was checked on 20 Dec; same Rishi clone voice. If N145 is done before 16:30, use the avatar as planned.

# 2027-01-03 evening (Sun 18:00 IST, RED accent): Real Estate Disasters #1

Carried over from plans/2026-12-30/evening (itself from 20 and 23 Dec; never published: N133, N143). Sunday evening is Real Estate Disasters under D127, and #1 is still unused. Build folder: **drafts/2026-12-20-real-estate-disasters-1** (README.md; the short cut script wins). Tonight voice-job.json, prep.py, captions.md and publish_requests.json were renamed from 2026-12-30-evening to 2027-01-03-evening (jobs/2027-01-03-evening-voice.json). The follow card says "TOMORROW: Billion Dollar Property #2", which is right for Sun 3 Jan (Monday evening is Billion Dollar Property). Full plan, hooks and sources: plans/2026-12-20/evening/plan.md.

- Series and episode: **Real Estate Disasters #1**. Topic: Amrapali, flats sold at about ₹1 per sq ft on paper, the 2019 Supreme Court takeover with NBCC finishing the towers, and the Supreme Court's Dec 2026 order to attach and auction promoters' properties to refund buyers. Names only the company and NBCC, no person, so no HOLD-REVIEW.
- **Format: D** ("kyun" explainer), short cut about 48 s.
- **Topic filter:** money pain, famous anchor, proof on screen (court orders). Passes 3.
- **Chosen hook (frame 0): "Noida mein flat. Sirf ₹1 per sq ft."**
- **Look: explainer world**, accent **RED #FF4B3E**, "slot_colour": "red" (series_cover.cjs takes "midday" for the red cover, as noted 19 Dec). Cover key disasters.
- Voice: "Rishi clone" (ElevenLabs JLgVelptv7yMGhTbvq2L). Voiced outro: "TrueYards ko follow karo, real estate ki aisi aur baatein ke liye."
- **Keyword kit: none** (ends on a debate question).
- Send test: yes, to the friend who bought an under-construction flat.
- Why it differs from the last 6 planned reels: the only builder collapse story; differs from tonight's morning (loan prepayment) and midday (reclamation map).
- Facts: rechecked tonight that the Supreme Court attach and auction order is reported as stated (the420.in; propnewstime.com; Outlook Business on NBCC's Amrapali flat auctions).
- Caption: drafts/2026-12-20-real-estate-disasters-1/captions.md (line 1 "Real Estate Disasters #1: Noida mein flat. Sirf ₹1 per sq ft.", source line, at most 5 hashtags, no AI line).

## Images (batch prep-2027-01-03)
None new. Uses library/media/2026-12-20-evening-* (batch prep-2026-12-20) and the build folder.
