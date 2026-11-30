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
