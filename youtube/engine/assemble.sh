set -e
cd /home/claude/dlf/v2
ENC="-c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p -r 30 -an"
for n in fields quote deeds banned title counter; do
  ffmpeg -v error -y -framerate 30 -i frames/$n/f%05d.jpg $ENC seg/g_$n.tmp.mp4 && mv seg/g_$n.tmp.mp4 seg/g_$n.mp4; done
: > list.txt
for s in s_night s_towers s_call s_collage s_highway g_fields g_quote s_village s_tractor g_deeds g_counter g_banned s_constr s_aerial g_title; do echo "file 'seg/$s.mp4'" >> list.txt; done
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy vid.mp4
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 vid.mp4); echo dur $D
M=/home/claude/tym/library/media
ffmpeg -v error -y -i vid.mp4 -i $M/dlf-s01.mp3 -i $M/dlf-music-b.mp3 -filter_complex "[1:a]adelay=0|0,apad[vo];[2:a]volume=0.16,afade=t=in:d=1.5,afade=t=out:st=$(python3 -c "print($D-2.5)"):d=2.5[mu];[vo][mu]amix=inputs=2:duration=first:normalize=0,atrim=duration=$D,loudnorm=I=-14:TP=-1.5[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart dlf_style_test.tmp.mp4 && mv dlf_style_test.tmp.mp4 dlf_style_test.mp4
ls -la dlf_style_test.mp4
