# Built Different #1 (18 Dec 2026 evening): ready except the voice

Everything is built and was dry-run with placeholder timing (dry.py). Missing: Rishi's cloned voice (ElevenLabs unpaid invoice, N133) and so the avatar clip.
To finish: 1) push voice-job.json as jobs/2026-12-18-evening-voice.json; 2) `python3 prep.py <take> 0.12 1.08` (keep face-audio.mp3 at 25 s or less; the dry run gives 25.0 s, so if it runs over make line 7 VISUAL); 3) push face-audio.mp3, render in HeyGen (VOICE.md), save as face.mp4; 4) run gfx.py, build.py (FACELESS=1 for the fallback), export.sh; 5) check frames, Gemini review, push the files and the requests in publish_requests.json (video, cover and captions already filled in).
Paths expect the repo at /home/claude/trueyards-media. Script trimmed from the plan's 195 words to 127 so it lands near 46 s (learning L33).
The Pixabay clips ty1218-e-printer-* and ty1218-e-layers-* are planes, water and megaphones: do not use. Better clips: library/stockvideo/ty1218c-* (stock/results/ty1218c.json). No real footage of a concrete printer was found, so the printer is code-drawn (gfx.py).
