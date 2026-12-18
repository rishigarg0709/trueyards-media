E="-c:v libx264 -profile:v high -level 5.1 -pix_fmt yuv420p -r 30 -g 60 -keyint_min 60 -sc_threshold 0 -c:a aac -b:a 192k -ar 48000 -movflags +faststart -preset veryfast"
ffmpeg -y -loglevel error -i reel-master.mp4 -vf scale=1440:2560:flags=lanczos $E -b:v 12M -maxrate 18M -bufsize 24M reel.mp4 &
ffmpeg -y -loglevel error -i reel-master.mp4 -vf scale=2160:3840:flags=lanczos $E -b:v 13M -maxrate 20M -bufsize 26M reel-yt.mp4 &
ffmpeg -y -loglevel error -i reel-master.mp4 -vf scale=1068:1900:flags=lanczos $E -b:v 5M -maxrate 7M -bufsize 10M reel-x.mp4 &
wait
