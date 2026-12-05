#!/bin/bash
# R072b: offer + target group from frame 0, short "lights out", end card at 6 s. Footage from R072/src.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r072b}; rm -rf $O/ov; node render.js $O/ov; S=../R072-5-tage-countdown/src/race.mp4
ffmpeg -y -loglevel error \
 -ss 0 -t 1 -i $S -ss 1.5 -t 1 -i $S -ss 3 -t 1 -i $S -ss 4 -t 1 -i $S -ss 5.5 -t 1 -i $S -ss 8.5 -t 1 -i $S -ss 12 -t 2.5 -i $S \
 -framerate 25 -i $O/ov/f%04d.png -ss 0 -t 9.5 -i $S \
 -filter_complex "
 [0:v]setpts=PTS-STARTPTS,fps=25[a0];[1:v]setpts=PTS-STARTPTS,fps=25[a1];[2:v]setpts=PTS-STARTPTS,fps=25[a2];[3:v]setpts=PTS-STARTPTS,fps=25[a3];[4:v]setpts=PTS-STARTPTS,fps=25[a4];[5:v]setpts=PTS-STARTPTS,fps=25[a5];[6:v]setpts=PTS-STARTPTS,fps=25[a6];
 [a0][a1][a2][a3][a4][a5][a6]concat=n=7:v=1:a=0,eq=saturation=0:contrast=1.12:brightness=-0.04,scale=1080:1920,setsar=1[bg];
 [bg][7:v]overlay=0:0:format=auto,format=yuv420p[v];
 [8:a]volume=0.9,afade=t=out:st=8.7:d=0.8[m];
 sine=f=880:d=0.18,volume=0.35,afade=t=out:st=0.12:d=0.06,asplit=5[b0][b1][b2][b3][b4];
 [b1]adelay=1000|1000[c1];[b2]adelay=2000|2000[c2];[b3]adelay=3000|3000[c3];[b4]adelay=4000|4000[c4];
 [m][b0][c1][c2][c3][c4]amix=inputs=6:normalize=0,atrim=0:9.5[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R072b.mp4
ffmpeg -y -loglevel error -ss 0.6 -i R072b.mp4 -frames:v 1 -q:v 3 cover.jpg
