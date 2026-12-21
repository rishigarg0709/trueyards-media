> 20 Dec 2026 update: the plan's text changes are in (late 1800s, half a century apart, 22 acres confirmed on Wikipedia; sea edge, 1920s reclamation and 1930s Art Deco row confirmed in the UNESCO / ICOMOS evaluation and Scroll.in). voice-job.json holds the new text. A full 1080p dry render with placeholder timing was checked: layout good, first 2 s brightness 128. Voice takes are now named 2026-12-22-midday-vo-t1 and -t2 (use the names you order on the day). Do not use mk.py again, it would bring the old text back.

# India's Hidden Maps #17 (18 Dec 2026 midday): ready except the voice

Everything is built and checked on stills with placeholder word timing. Missing: Tara's voice (ElevenLabs payment block, N133). YouTube Shorts only (D127).

To finish once the invoice is paid (repo at /home/claude/trueyards-media):
1. Copy voice-job.json to jobs/<new name>.json, push, wait for library/media/2026-12-22-midday-vo-t1 and -t2. Pick the better take.
2. In this folder: `python3 ../../scripts/reel/vo_align.py ../../library/media/<take>.mp3 ../../library/media/<take>.align.json . 0.25`. If the body runs past 47 s before "Follow", speed vo.wav up to 1.12x with atempo and divide the times in words.json by the same factor.
3. `mkdir -p gfx; cp ../../library/music/T/upbeat-pulse-108bpm-jakarta.mp3 music.mp3; ffmpeg -ss 1 -i ../../library/stockvideo/ty1218-d-waves-2.mp4 -frames:v 1 gfx/sea.png; python3 hero.py; SC=2 python3 build.py` (check stills first with SC=1 STILLS=0,10,23,30,40).
4. Export reel-yt.mp4 at 2160x3840, about 12 Mbps and under 95 MB, with first 2 s YAVG at least 90. Commit, run the Gemini review, then push publish_request.json to social/requests/<date>-midday-yt.json.
5. The follow card promises garbage mountains next (Hidden Maps #18). Change NEXT in build.py if the order changes.
