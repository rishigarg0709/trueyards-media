# Rishi's AI voice (TrueYards)

Approved by Rishi on 30 Nov 2026 16:29 IST ("Both generations are really looking good. I really loved both"), after the first take sounded unnatural.

## Setup that worked
- ElevenLabs voice: **TY Rishi**, voice_id `JLgVelptv7yMGhTbvq2L` (Instant Voice Clone, made 30 Nov from about 3 minutes of his own recordings, with his spoken consent; Creator plan).
- Model: **`eleven_v4`**. Do not use eleven_multilingual_v2 for this voice: it kept his sound but lost the Indian accent and rhythm.
- In cloud_media.py voice jobs pass `"voice_id": "JLgVelptv7yMGhTbvq2L", "model": "eleven_v4"`.

## How to write for this voice (the script matters as much as the model)
- Write the way he talks, not polished written English. Short sentences. Open with a question to the viewer.
- Indian English and light Hinglish where it is natural: "Bas", "na?", "Follow karo", "dekhiye". One or two per reel, not every line.
- Put the pauses in the text: "..." for a beat, a full stop for a breath, a question mark for a lift.
- First person, his view: "I'm Rishi, from TrueYards."

Approved test script (about 27 s):
> Have you noticed this? Almost every house in India... has one wall that is never painted. The side wall. Bas, plain cement. And the reason is actually very simple. The builder knows that, one day, your neighbour will build his house right next to it. So... why spend money painting a wall that nobody will ever see? Makes sense, na? I'm Rishi, from TrueYards. Follow karo, and every day, I'll explain one such thing about property.

## Rules
- Directive D83: nothing in his voice or face is published, and the daily reels do not change, until Rishi has seen the pilot and says go.
- Every reel with his AI voice or avatar says it is AI-assisted.
- Never use this voice for anything Rishi did not approve, and never clone anyone else's voice.
- His raw recordings stay out of this public repo (they are in his Mac Forteasia folder, creative/rishi-avatar).
- If the accent or rhythm drifts again, the fix is a Professional Voice Clone (one slot on the Creator plan) from 30 to 60 minutes of his natural speech.

## Avatar reels: rules and setup (Directive D86, Rishi 30 Nov 18:05, after the first pilot)
- Never say his name ("I'm Rishi" is out). Light, natural Hinglish (a few words per reel: "Kabhi notice kiya?", "Toh ... kyun nahi?", "Matlab", "bas", "Achha laga? Follow karo TrueYards").
- End with a short voiced outro asking to follow TrueYards (part of the same voice take), plus a "Follow @trueyards.in" pill on screen.
- Face only for the intro, one middle line and the outro (about 15 to 20 s); visuals carry the rest. Cut those parts from the full voice take, join them with 0.6 s gaps into one audio file, render that once in HeyGen, then cut the render back into the reel at the same offsets (lag measured 0 on 30 Nov).
- HeyGen (Pro plan, bought 30 Nov): Digital Twin "Rishi Garg", Mode Pro (Avatar 6 Pro), More expressive motion OFF, Voice Mirroring OFF, 1080p, watermark off. Custom motion: "Natural and relaxed, like explaining something interesting to a friend across the table. Warm, confident expression with a slight smile at the start and end. Natural conversational hand gestures on key points, smooth and unhurried, hands come to rest between them. Real eye contact with the camera, small natural head movements and nods. No exaggerated or fast movements. Mature and premium."
- Voice: eleven_v4, stability 0.45, similarity 0.75; full take sped 1.05 to 1.08x.
- Every frame carries the label "AI-assisted voice and avatar".

## Edit format for avatar reels (Rishi, 30 Nov 18:49, after studying Vaibhav Sisinty's reels)
- Language from the next reel: about 95% English, 5% Hindi (a pinch only, one or two words per reel).
- Three layouts that keep switching: full face; full visual; split (visual on the top half, face on the bottom half, face frame cropped from row ~470). Split is the default while he speaks over a visual.
- ONE caption system: constant spoken captions (Inter Display ExtraBold 54, white on a soft dark pill), with the key fact or figure shown big (Inter Display Black 112, number on a cyan block) as part of the same caption. No separate headline blocks. Caption position: centre (960) on full visuals, just above the seam on split, chest height (1420) on full face.
- Reference build: drafts/avatar-pilot-2026-11-30/build2.py style (local), first reel "metros on pillars" 30 Nov.

## HeyGen from the cloud (connector added by Rishi 30 Nov 21:30; checked from this chat)
- Account on the Pro plan, 1,000 credits a month (957 left on 30 Nov after the pilot, resets 30 Dec). Digital twin look "Rishi Garg -- 1", look id 9f9e0eef7b414086a8f5512bdb673183 (group a45c4447f2f34a1c9e4a01a504668094), portrait 720x1280 source.
- Make the face parts with HeyGen tool create_video_from_avatar: avatarId = that look id, audioUrl = the public raw GitHub URL of the face-parts mp3 pushed to trueyards-media (or audioAssetId after an upload), aspectRatio "9:16", resolution "1080p", engine {"type": "heygen-avatar-6"} (Avatar 6 Pro, Rishi bought Pro for it), motionExpressiveness "less" (Rishi, 30 Nov 21:32: tone the face down; 21:33: keep the hand gestures, the motion prompt below overrides the dial for hands), motionPrompt = "Calm, composed and warm, like a confident professional explaining something interesting. Relaxed, neutral face with only a faint smile at the start and end; no wide smiles, no raised eyebrows, no exaggerated mouth shapes. Natural conversational hand gestures on key points (as many as in the 30 Nov pilot; Rishi wants these), smooth and unhurried, hands rest between them. Steady eye contact with the camera, small natural nods. Mature and premium." Then poll get_video until completed and download the video URL for the edit (do not call show_video; it is A-roll for the edit).
- Never render the full voice track: only the face parts (D86). Never publish anything with his face or voice unless the directives in force allow it (D83).

## Update, Rishi 30 Nov 23:07 to 23:14
- No on-screen AI badges ("AI-assisted voice and avatar", "AI visualisation"); no AI line in any caption or post text either (Rishi, 2 Dec 16:33: "remove it from everywhere"); the only disclosure left is YouTube's synthetic-media setting. This replaces the "every frame keeps the AI-assisted label" part of D83/D86/D87.
- Scripts are 100% English from 2 Dec (no Hindi words, replaces the 95/5 rule).
- Voiced outro, exactly: "Follow TrueYards for more such content about real estate." The next episode shows only on the animated follow card.
- Hooks: 5 options per script, the strongest one (see learnings/SERIES_PLAYBOOK.md "Hook rules").
