#!/bin/bash
# R072c: R072b plus Higgsfield hologram shots. 0-2 s: the car builds itself from a wireframe hologram
# (holo_garage reversed), 3-4 s: digital scan runs over the wheel. Overlay and sound as in R072b.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r072c}; rm -rf $O/ov; node render.js $O/ov
S=../R072-5-tage-countdown/src/race.mp4; G=src/holo_garage.mp4; W=src/holo_wheel.mp4
ffmpeg -y -loglevel error \
 -i $G -ss 3 -t 1 -i $S -i $W -ss 5.5 -t 1 -i $S -ss 8.5 -t 1 -i $S -ss 12 -t 2.5 -i $S \
 -framerate 25 -i $O/ov/f%04d.png -ss 0 -t 9.5 -i $S \
 -filter_complex "
 [0:v]reverse,setpts=(PTS-STARTPTS)*2/5.2,fps=25,trim=0:2,setpts=PTS-STARTPTS[a0];
 [1:v]setpts=PTS-STARTPTS,fps=25[a1];
 [2:v]trim=0.6:3.6,setpts=(PTS-STARTPTS)/3,fps=25,trim=0:1,setpts=PTS-STARTPTS[a2];
 [3:v]setpts=PTS-STARTPTS,fps=25[a3];[4:v]setpts=PTS-STARTPTS,fps=25[a4];[5:v]setpts=PTS-STARTPTS,fps=25[a5];
 [a0][a1][a2][a3][a4][a5]concat=n=6:v=1:a=0,eq=saturation=0:contrast=1.12:brightness=-0.04,scale=1080:1920,setsar=1[bg];
 [bg][6:v]overlay=0:0:format=auto,format=yuv420p[v];
 [7:a]volume=0.9,afade=t=out:st=8.7:d=0.8[m];
 sine=f=880:d=0.18,volume=0.35,afade=t=out:st=0.12:d=0.06,asplit=5[b0][b1][b2][b3][b4];
 [b1]adelay=1000|1000[c1];[b2]adelay=2000|2000[c2];[b3]adelay=3000|3000[c3];[b4]adelay=4000|4000[c4];
 [m][b0][c1][c2][c3][c4]amix=inputs=6:normalize=0,atrim=0:9.5[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R072c.mp4
ffmpeg -y -loglevel error -ss 0.3 -i R072c.mp4 -frames:v 1 -q:v 3 cover.jpg
