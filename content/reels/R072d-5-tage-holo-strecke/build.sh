#!/bin/bash
# R072d: like R072c, but without the "Lights out" scene. From 5.0 s the end card "5 Tage KI-Challenge"
# sits on a Higgsfield hologram race track (src/holo_track.mp4, magi_2, kept in blue). 11.3 s total.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r072d}; [ -d $O/ov ] || node render.js $O/ov
S=../R072-5-tage-countdown/src/race.mp4; G=src/holo_garage.mp4; W=src/holo_wheel.mp4; T=src/holo_track.mp4; V=stimmen/orion_vo.mp3
# phrase: source start,end -> placement in the reel (s)
VO="0.00,0.95,0.15 1.40,2.63,1.25 3.10,4.10,2.65 4.40,5.58,3.75 9.06,11.07,5.15 11.50,13.19,7.30 13.45,14.15,9.15 14.40,15.30,10.00"
VF=""; VL=""; i=0
for seg in $VO; do IFS=, read a b at <<<"$seg"; ms=$(python3 -c "print(int($at*1000))")
  VF="$VF[8:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($b-$a-0.05,2))"):d=0.05,adelay=$ms|$ms[v$i];"; VL="$VL[v$i]"; i=$((i+1)); done
ffmpeg -y -loglevel error \
 -i $G -ss 3 -t 1 -i $S -i $W -ss 5.5 -t 1 -i $S -i $T \
 -framerate 25 -i $O/ov/f%04d.png -ss 0 -t 11.3 -i $S -i $V -i $V \
 -filter_complex "
 [0:v]reverse,setpts=(PTS-STARTPTS)*2/5.2,fps=25,trim=0:2,setpts=PTS-STARTPTS[a0];
 [1:v]setpts=PTS-STARTPTS,fps=25[a1];
 [2:v]trim=0.6:3.6,setpts=(PTS-STARTPTS)/3,fps=25,trim=0:1,setpts=PTS-STARTPTS[a2];
 [3:v]setpts=PTS-STARTPTS,fps=25[a3];
 [a0][a1][a2][a3]concat=n=4:v=1:a=0,scale=1080:1920,setsar=1,eq=saturation=0:contrast=1.12:brightness=-0.04[bw];
 [4:v]setpts=(PTS-STARTPTS)*1.26,fps=25,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=0:6.3,setpts=PTS-STARTPTS[tr];
 [bw][tr]concat=n=2:v=1:a=0,format=yuv420p[bg];
 [bg][5:v]overlay=0:0:format=auto,format=yuv420p[v];
 [6:a]volume=0.4,afade=t=out:st=10.3:d=1[m];
 $VF ${VL}amix=inputs=$i:normalize=0,volume=1.5[vo];
 sine=f=880:d=0.18,volume=0.15,afade=t=out:st=0.12:d=0.06,asplit=5[b0][b1][b2][b3][b4];
 [b1]adelay=1000|1000[c1];[b2]adelay=2000|2000[c2];[b3]adelay=3000|3000[c3];[b4]adelay=4000|4000[c4];
 [m][vo][b0][c1][c2][c3][c4]amix=inputs=7:normalize=0,atrim=0:11.3,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R072d.mp4
ffmpeg -y -loglevel error -ss 0.3 -i R072d.mp4 -frames:v 1 -q:v 3 cover.jpg
