#!/bin/bash
# Builds R073.mp4: screen recording (hook part slowed) + overlay PNGs (render.js) + Mixkit music.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r073}; rm -rf $O/ov; node render.js $O/ov; S=src/dashboard.mov
ffmpeg -y -loglevel error -i $S -framerate 25 -i $O/ov/f%04d.png -ss 16 -t 10.2 -i ../../musik/frei/deep-urban.mp3 \
 -filter_complex "
 [0:v]split[x][y];
 [x]trim=0:1.2,setpts=2*(PTS-STARTPTS)[a];
 [y]trim=1.2:5.28,setpts=(PTS-STARTPTS)/0.85[b];
 [a][b]concat=n=2:v=1:a=0,fps=25,scale=1080:-2,crop=1080:1920:0:60,tpad=stop_mode=clone:stop_duration=4,trim=0:10.2,setsar=1[bg];
 [bg][1:v]overlay=0:0:format=auto,format=yuv420p[v];
 [2:a]afade=t=in:d=0.05,afade=t=out:st=9.3:d=0.9,volume=0.9[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R073.mp4
ffmpeg -y -loglevel error -ss 1.0 -i R073.mp4 -frames:v 1 -q:v 3 cover.jpg
