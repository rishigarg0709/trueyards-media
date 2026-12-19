#!/bin/bash
# Rebuilds img/ and the guide audio for this music-only reel from files already in the repo (run from the repo root).
set -e; R=reels/2026-12-19-music-parking-price; mkdir -p $R/img/hk
cp library/brand/trueyards-icon.png $R/img/logo.png; cp reels/2026-11-28-music-road-level/img/grain.png $R/img/
cp library/stock/mr1219-garage.jpg $R/img/garage.jpg      # Claudio Schwarz / Unsplash
cp library/stock/mr1219-supercar.jpg $R/img/supercar.jpg  # Rishabh Patel / Unsplash
cp library/stock/mr1219-peak.jpg $R/img/peak.jpg          # Dario / Unsplash, view from Victoria Peak
for n in hook bedroom reveal nine; do [ -f library/media/mr1219-$n-4k.jpg ] && cp library/media/mr1219-$n-4k.jpg $R/img/$n.jpg; done  # Gemini Pro, labelled Illustration
python3 $R/clean_car.py  # paints out the car badge, softens the passers-by
# Real drone footage, ImbaStock / Pixabay (id 246845), as 30 fps frames
ffmpeg -v error -y -ss 4 -t 2.6 -i library/stockvideo/mr1219-hk-1.mp4 -vf "minterpolate=fps=30:mi_mode=mci,crop=810:1440:900:0,scale=1440:2560:flags=lanczos" -q:v 3 -start_number 1 $R/img/hk/%03d.jpg
# Guide bed: our own ElevenLabs track upbeat-pulse-108bpm-jakarta.mp3 (measured 107.984 BPM) sped to 110 BPM, downbeat on 0:00, -19 LUFS
ffmpeg -y -v error -i library/music/T/upbeat-pulse-108bpm-jakarta.mp3 -af atempo=1.018670 -ar 48000 $R/bed110.wav
ffmpeg -y -v error -ss 0.043 -t 24.118 -i $R/bed110.wav -af "afade=t=in:d=0.01,afade=t=out:st=22.9:d=1.2,loudnorm=I=-19:TP=-2:LRA=11" -ar 48000 -ac 2 $R/audio.wav
# Render: scripts/reel/render.sh $R, then reel.mp4 -> reel-guide.mp4 and a copy with -an -> reel-silent.mp4
