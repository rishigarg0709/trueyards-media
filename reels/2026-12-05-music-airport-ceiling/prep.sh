#!/bin/bash
# Rebuilds img/ and the guide audio for this music-only reel from files already in the repo (run from the repo root).
set -e; R=reels/2026-12-05-music-airport-ceiling; mkdir -p $R/img
cp library/brand/trueyards-icon.png $R/img/logo.png; cp reels/2026-11-28-music-road-level/img/grain.png $R/img/
for n in wing wing2 bandra; do cp library/stock/mr1205-$n.jpg $R/img/$n.jpg; done      # Unsplash, Zoshua Colah (wing, wing2, bandra)
for n in skyline runway crane cut; do cp library/media/mr1205-$n-4k.jpg $R/img/$n.jpg; done   # Gemini (jobs/2026-12-05-music-ceiling.json), labelled Illustration
# Gemini returned the skyline sideways: rotate and mirror it into a landscape panel
python3 -c "from PIL import Image;Image.open('$R/img/skyline.jpg').rotate(90,expand=True).transpose(Image.FLIP_LEFT_RIGHT).save('$R/img/wide.jpg',quality=93)"
# Guide bed: library/music/E/minimal-electronic-99bpm-bk.mp3 sped to 110 BPM (atempo 1.10664), first downbeat at 2.159 s, -19 LUFS
ffmpeg -y -v error -ss 0.65 -i library/music/E/minimal-electronic-99bpm-bk.mp3 -af atempo=1.10664 -ar 44100 $R/bed110.wav
ffmpeg -y -v error -ss 2.159 -t 21.936 -i $R/bed110.wav -af "afade=t=in:d=0.02,afade=t=out:st=20.736:d=1.2,loudnorm=I=-19:TP=-2:LRA=11" -ar 48000 -ac 2 $R/audio.wav
# Render: scripts/reel/render.sh $R, then reel.mp4 -> reel-guide.mp4 and a copy with -an -> reel-silent.mp4
