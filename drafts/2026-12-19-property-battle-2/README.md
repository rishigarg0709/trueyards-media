# Property Battle #2 (19 Dec 2026 morning): ready except the voice

Everything is built and was rendered in full with placeholder timing and a stand-in face; frames checked. Missing: the two voices (Rishi's clone and Jessa, ElevenLabs payment block, N133) and so the avatar clip.
To finish: 1) copy voice-job.json to jobs/ and push; 2) when library/media has the three takes, `python3 prep.py <1 or 2> 1.06` (full_vo, lines, words, ans, face audio, face plan); 3) push face-audio.mp3, render in HeyGen (VOICE.md), fetch-images, save as face.mp4; 4) copy library/media/2026-12-17-morning-music.mp3 to music.mp3, run gfx.py, build.py, export.sh; 5) check frames, Gemini review, push the files, then the requests in publish_requests.json (written by mkcap.py).
Paths in gfx.py and build.py expect the repo at /home/claude/trueyards-media. If it goes out on another day, change "Tuesday" on the follow card (gfx.py follow()).
Before publishing, reopen the three source pages in captions.md if you can: on 19 Dec only the 125% and 117% growth figures were reconfirmed (from search headlines).
