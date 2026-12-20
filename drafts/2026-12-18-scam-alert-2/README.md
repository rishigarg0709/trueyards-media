# Scam Alert #2 (18 Dec 2026 morning): ready except the voice

Everything is built and was dry-run with placeholder timing. Missing: Rishi's cloned voice (ElevenLabs payment block, N133) and so the avatar clip.
To finish: 1) push jobs/2026-12-21-morning-voice.json (copy of voice-job.json, 123-word script of 20 Dec); 2) put the take in library/media, `python3 prep.py <take> 0.12 1.08` (keep face-audio.mp3 at 25 s or less); 3) push face-audio.mp3, render in HeyGen (VOICE.md), save as face.mp4; 4) copy library/media/2026-12-17-morning-music.mp3 to music.mp3, run gfx.py, build.py, export.sh; 5) check frames, Gemini review, push files and the requests in publish_requests.json (video, cover and captions already filled in).
Paths in gfx.py and build.py expect the repo at /home/claude/trueyards-media. Stock clips: library/stockvideo/ty1218b-*.
