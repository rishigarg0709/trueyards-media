#!/bin/bash
# Rebuilds img/ and the guide audio for this music-only reel from files already in the repo (run from the repo root).
set -e; R=reels/2026-12-26-music-airport-hill; mkdir -p $R/img/tk $R/img/bl $R/img/ld
cp library/brand/trueyards-icon.png $R/img/logo.png; cp reels/2026-11-28-music-road-level/img/grain.png $R/img/
for n in hook before scale blast river; do cp library/media/mr1226-$n-4k.jpg $R/img/$n.jpg; done  # Gemini Pro, labelled Illustration
python3 $R/crop_band.py  # hook and blast came back letterboxed: keep the band, cut 9:16
# Real stock footage (Pixabay Content License), cropped to 9:16 and resampled to 30 fps frames
V="fps=30,crop=ih*9/16:ih,scale=1440:2560:flags=lanczos,eq=brightness=0.02:saturation=1.05"
ffmpeg -v error -y -ss 1.0 -t 2.3 -i library/stockvideo/ty1216-takeoff-3.mp4 -vf "fps=30,crop=ih*9/16:ih:'max(0,min(iw-ow,-114+670*t))':0,scale=1440:2560:flags=lanczos,eq=brightness=0.04:saturation=1.1" -q:v 3 -start_number 1 $R/img/tk/%03d.jpg   # GreenCardShow / Pixabay 166059
ffmpeg -v error -y -ss 0.5 -t 2.3 -i library/stockvideo/mr1226-blast-1.mp4 -vf "$V" -q:v 3 -start_number 1 $R/img/bl/%03d.jpg     # AminRajput21 / Pixabay 389924
ffmpeg -v error -y -ss 2.0 -t 2.3 -i library/stockvideo/mr1226-land-3.mp4 -vf "$V" -q:v 3 -start_number 1 $R/img/ld/%03d.jpg      # AS_Photography / Pixabay 10690
# Guide bed: our own saved track library/music/C/warm-hybrid-104bpm-rods.mp3 sped to 110 BPM (atempo 1.057692), downbeat at 3.057 s, -19 LUFS
# (no new ElevenLabs track: ElevenLabs refuses every job for payment, N133)
ffmpeg -y -v error -i library/music/C/warm-hybrid-104bpm-rods.mp3 -af atempo=1.057692 -ar 44100 $R/bed110.wav
ffmpeg -y -v error -ss 3.057 -t 24.118 -i $R/bed110.wav -af "afade=t=in:d=0.02,afade=t=out:st=22.9:d=1.2,loudnorm=I=-19:TP=-2:LRA=11" -ar 48000 -ac 2 $R/audio.wav
# Render: END=24.118 scripts/reel/render.sh $R, then reel.mp4 -> reel-guide.mp4 and a copy with -an -> reel-silent.mp4
