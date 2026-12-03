#!/bin/bash
# usage: export.sh <source reel>  -> reel.mp4 (1080x1920), reel-yt.mp4, reel-x.mp4 (1068x1900)
set -e; S=$1
[ "$S" != reel.mp4 ] && cp $S reel.mp4
cp reel.mp4 reel-yt.mp4
ffmpeg -y -loglevel error -i reel.mp4 -vf scale=1068:1900,setsar=1 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a copy reel-x.mp4
ls -la reel*.mp4
