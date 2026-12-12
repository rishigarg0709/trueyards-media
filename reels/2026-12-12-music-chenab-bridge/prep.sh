#!/bin/bash
# Rebuilds img/ and the guide audio for this music-only reel from files already in the repo (run from the repo root).
set -e; R=reels/2026-12-12-music-chenab-bridge; mkdir -p $R/img
cp library/brand/trueyards-icon.png $R/img/logo.png; cp reels/2026-11-28-music-road-level/img/grain.png $R/img/
cp library/stock/mr1212-krcl.jpg $R/img/krcl.jpg        # Konkan Railway Corporation, GODL-India, Wikimedia Commons 2023
cp library/stock/mr1212-eiffel.jpg $R/img/eiffel.jpg    # Pedro Gandra / Unsplash
python3 -c "from PIL import Image;im=Image.open('library/stock/mr1212-aerial17.jpg');w,h=im.size;im.crop((0,0,w,int(h*0.86))).save('$R/img/aerial17.jpg',quality=92)"  # Ojhayogesh, CC BY-SA 4.0 (date stamp cropped off)
for n in hero arch wind below train; do cp library/media/mr1212-$n-4k.jpg $R/img/$n.jpg; done  # Gemini Pro from the KRCL photo (jobs/2026-12-12-music-chenab-images.json), labelled Illustration
python3 -c "from PIL import Image;im=Image.open('$R/img/train.jpg');w,h=im.size;im.crop((0,int(h*.18),w,h)).save('$R/img/train.jpg',quality=93)"  # drop a dark band Gemini left at the top
# Guide bed: library/music/C/warm-hybrid-104bpm-rods.mp3 sped to 110 BPM (atempo 1.057692), downbeat at 3.057 s, -19 LUFS
# (the new ElevenLabs bed came back at about 81 BPM, not 110, so it is kept as library/music/C/epic-hybrid-81bpm-chenab.mp3 and not used here)
ffmpeg -y -v error -i library/music/C/warm-hybrid-104bpm-rods.mp3 -af atempo=1.057692 -ar 44100 $R/bed110.wav
ffmpeg -y -v error -ss 3.057 -t 21.936 -i $R/bed110.wav -af "afade=t=in:d=0.02,afade=t=out:st=20.736:d=1.2,loudnorm=I=-19:TP=-2:LRA=11" -ar 48000 -ac 2 $R/audio.wav
# Render: scripts/reel/render.sh $R, then reel.mp4 -> reel-guide.mp4 and a copy with -an -> reel-silent.mp4
