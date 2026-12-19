# Property News: UP-RERA (19 Dec 2026 midday, YouTube Shorts only): ready except the voice

Full dry render at 1080p checked with placeholder word timing (19 Dec 12:45). Missing: Tara's voice (ElevenLabs payment block, N133).
**It is news: publish on 19 Dec 2026 only. After that, drop it or rewrite it as an explainer.**

To finish once the invoice is paid (repo at /home/claude/trueyards-media):
1. Copy jobs/2026-12-19-midday-voice.json (or voice-job.json here) to jobs/<new name>.json and push; wait for library/media/2026-12-19-midday-vo-t1 and -t2.
2. In this folder: `python3 ../../scripts/reel/vo_align.py ../../library/media/<take>.mp3 ../../library/media/<take>.align.json . 0.25`. If the body runs past 47 s before "Follow", speed vo.wav up to 1.12x with atempo and divide the times in words.json by the same factor.
3. `SC=1 STILLS=0,5,10,20,30,40 python3 build.py`, look, then `SC=2 python3 build.py` (writes reel-master.mp4 at 2160x3840).
4. Export reel-yt.mp4 (2160x3840, about 12 Mbps, under 95 MB; first 2 s YAVG at least 90), commit, run the Gemini review, then push publish_request.json to social/requests/2026-12-19-midday-yt.json.
