#!/bin/bash
# R072c: R072b plus Higgsfield hologram shots and voice-over (Orion, same narrator as R061 "Lost mit KI").
# 0-2 s: car builds itself from a wireframe hologram (holo_garage reversed), 3-4 s: digital scan over the wheel.
# Lights out 5.0-7.3 s, end card from 7.3 s, 12.5 s total. Voice phrases are cut from stimmen/orion_vo.mp3 with tighter pauses.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r072c}; rm -rf $O/ov; node render.js $O/ov
S=../R072-5-tage-countdown/src/race.mp4; G=src/holo_garage.mp4; W=src/holo_wheel.mp4; V=stimmen/orion_vo.mp3
# phrase: source start,end -> placement in the reel (s)
VO="0.00,0.95,0.15 1.40,2.63,1.25 3.10,4.10,2.65 4.40,5.58,3.75 9.06,11.07,5.25 11.50,13.19,7.50 13.45,14.15,9.40 14.40,15.30,10.30"
VF=""; VL=""; i=0
for seg in $VO; do IFS=, read a b at <<<"$seg"; ms=$(python3 -c "print(int($at*1000))")
  VF="$VF[9:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($b-$a-0.05,2))"):d=0.05,adelay=$ms|$ms[v$i];"; VL="$VL[v$i]"; i=$((i+1)); done
ffmpeg -y -loglevel error \
 -i $G -ss 3 -t 1 -i $S -i $W -ss 5.5 -t 1 -i $S -ss 8.5 -t 2.3 -i $S -ss 12 -t 3.1 -i $S \
 -framerate 25 -i $O/ov/f%04d.png -ss 0 -t 12.5 -i $S -i $V -i $V \
 -filter_complex "
 [0:v]reverse,setpts=(PTS-STARTPTS)*2/5.2,fps=25,trim=0:2,setpts=PTS-STARTPTS[a0];
 [1:v]setpts=PTS-STARTPTS,fps=25[a1];
 [2:v]trim=0.6:3.6,setpts=(PTS-STARTPTS)/3,fps=25,trim=0:1,setpts=PTS-STARTPTS[a2];
 [3:v]setpts=PTS-STARTPTS,fps=25[a3];[4:v]setpts=PTS-STARTPTS,fps=25[a4];
 [5:v]setpts=(PTS-STARTPTS)*1.75,fps=25,trim=0:5.2,setpts=PTS-STARTPTS[a5];
 [a0][a1][a2][a3][a4][a5]concat=n=6:v=1:a=0,eq=saturation=0:contrast=1.12:brightness=-0.04,scale=1080:1920,setsar=1[bg];
 [bg][6:v]overlay=0:0:format=auto,format=yuv420p[v];
 [7:a]volume=0.4,afade=t=out:st=11.5:d=1[m];
 $VF ${VL}amix=inputs=$i:normalize=0,volume=1.5[vo];
 sine=f=880:d=0.18,volume=0.15,afade=t=out:st=0.12:d=0.06,asplit=5[b0][b1][b2][b3][b4];
 [b1]adelay=1000|1000[c1];[b2]adelay=2000|2000[c2];[b3]adelay=3000|3000[c3];[b4]adelay=4000|4000[c4];
 [m][vo][b0][c1][c2][c3][c4]amix=inputs=7:normalize=0,atrim=0:12.5,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R072c.mp4
ffmpeg -y -loglevel error -ss 0.3 -i R072c.mp4 -frames:v 1 -q:v 3 cover.jpg
