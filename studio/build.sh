#!/bin/bash
# usage: build.sh epN.py audio.wav length out.mp4  (renders two halves in parallel, joins, adds sound)
set -e; HALF=$(python3 -c "print(round($3/2,1))"); rm -f h1.mp4 h2.mp4
python3 $1 0 $HALF h1.mp4 & X=$!; python3 $1 $HALF $3 h2.mp4 & Z=$!; wait $X; wait $Z
printf "file h1.mp4\nfile h2.mp4\n" > hl.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i hl.txt -i $2 -map 0:v -map 1:a -c:v copy -af ${AF:-loudnorm=I=-15.5:TP=-1.5:LRA=11} -ar 44100 -c:a aac -b:a 192k -movflags +faststart -t $3 $4
ffprobe -v error -show_entries stream=codec_name,nb_frames,duration -of csv $4
