#!/bin/bash
# Rebuilds img/ and the guide audio for this music-only reel from files already in the repo (run from the repo root).
set -e; R=reels/2027-01-02-music-bigha; mkdir -p $R/img/{hk,uk,hp,rj,pf}
cp library/brand/trueyards-icon.png $R/img/logo.png; cp reels/2026-11-28-music-road-level/img/grain.png $R/img/
# Real stock footage (Pixabay Content License, representative), cropped to 9:16 at 30 fps. No generated images in this reel.
V="fps=30,crop=ih*9/16:ih,scale=1440:2560:flags=lanczos,eq=brightness=0.03:saturation=1.08"
ffmpeg -v error -y -ss 1.0 -t 2.4 -i library/stockvideo/ty1216e-farm-1.mp4 -vf "fps=30,crop=ih*9/16:ih:'(iw-ow)*0.04+90*t':0,scale=1440:2560:flags=lanczos,eq=brightness=0.06:saturation=1.12" -q:v 3 -start_number 1 $R/img/hk/%03d.jpg  # vikashkr50 / Pixabay 175816 (Ladakh)
ffmpeg -v error -y -ss 4.0 -t 2.4 -i library/stockvideo/ty1216e-farm-2.mp4 -vf "$V" -q:v 3 -start_number 1 $R/img/uk/%03d.jpg  # vikashkr50 / Pixabay 175815
ffmpeg -v error -y -ss 14.0 -t 2.4 -i library/stockvideo/ty1216e-farm-1.mp4 -vf "fps=30,crop=ih*9/16:ih:'(iw-ow)*0.15':0,scale=1440:2560:flags=lanczos,eq=brightness=0.03:saturation=1.08" -q:v 3 -start_number 1 $R/img/hp/%03d.jpg
ffmpeg -v error -y -ss 2.0 -t 2.4 -i library/stockvideo/ty1216e-aerial-3.mp4 -vf "fps=30,crop=ih*9/16:ih:'(iw-ow)*0.55':0,scale=1440:2560:flags=lanczos,eq=brightness=0.03:saturation=1.08" -q:v 3 -start_number 1 $R/img/rj/%03d.jpg  # abhitoshniwal69 / Pixabay 97919 (Pushkar)
ffmpeg -v error -y -ss 15.0 -t 2.4 -i library/stockvideo/ty1216e-farm-2.mp4 -vf "fps=30,crop=ih*9/16:ih:'(iw-ow)*0.7':0,scale=1440:2560:flags=lanczos,eq=brightness=0.04:saturation=1.08" -q:v 3 -start_number 1 $R/img/pf/%03d.jpg
# Guide bed: our saved track library/music/T/carnatic-pulse-104bpm-blr-lakes.mp3 sped to 110 BPM (atempo 1.057692), downbeat at 2.229 s (beats.py), -19 LUFS
# (no new ElevenLabs track: ElevenLabs refuses jobs for payment, N133)
ffmpeg -y -v error -i library/music/T/carnatic-pulse-104bpm-blr-lakes.mp3 -af atempo=1.057692 -ar 44100 $R/bed110.wav
ffmpeg -y -v error -ss 2.229 -t 24.118 -i $R/bed110.wav -af "afade=t=in:d=0.02,afade=t=out:st=22.9:d=1.2,loudnorm=I=-19:TP=-2:LRA=11" -ar 48000 -ac 2 $R/audio.wav
# Render: END=24.118 scripts/reel/render.sh $R, then reel.mp4 -> reel-guide.mp4 and a copy with -an -> reel-silent.mp4
