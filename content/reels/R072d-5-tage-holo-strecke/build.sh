#!/bin/bash
# R072d: like R072c, but without the "Lights out" scene. From 5.0 s the end card "5 Tage KI-Challenge"
# sits on a Higgsfield hologram race track (src/holo_track.mp4, magi_2, kept in blue). 11.8 s total. Sound: Epidemic Sound via Higgsfield (sci-fi drone, riser+impact at 5.0 s, tech whoosh per number); new voice-over (Orion) stimmen/orion_vo2.mp3.
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/r072d}; [ -d $O/ov ] || node render.js $O/ov
S=../R072-5-tage-countdown/src/race.mp4; G=src/holo_garage.mp4; W=src/holo_wheel.mp4; T=src/holo_track.mp4; V=stimmen/orion_vo2.mp3; D=sfx/drone.mp3; R=sfx/rise_boom.mp3; WH=sfx/whoosh.mp3
# phrase: source start,end -> placement in the reel (s)
VO="0.00,3.96,0.15 4.33,5.28,4.20 5.52,6.21,5.25 6.42,7.72,6.02 7.96,9.35,7.40 9.64,11.29,8.90 11.54,12.20,10.65"
VF=""; VL=""; i=0
for seg in $VO; do IFS=, read a b at <<<"$seg"; ms=$(python3 -c "print(int($at*1000))")
  VF="$VF[7:a]atrim=$a:$b,asetpts=PTS-STARTPTS,afade=t=in:d=0.03,afade=t=out:st=$(python3 -c "print(round($b-$a-0.05,2))"):d=0.05,adelay=$ms|$ms[v$i];"; VL="$VL[v$i]"; i=$((i+1)); done
ffmpeg -y -loglevel error \
 -i $G -ss 3 -t 1 -i $S -i $W -ss 5.5 -t 1 -i $S -i $T \
 -framerate 25 -i $O/ov/f%04d.png -i $D -i $V -i $R -i $WH \
 -filter_complex "
 [0:v]reverse,setpts=(PTS-STARTPTS)*2/5.2,fps=25,trim=0:2,setpts=PTS-STARTPTS[a0];
 [1:v]setpts=PTS-STARTPTS,fps=25[a1];
 [2:v]trim=0.6:3.6,setpts=(PTS-STARTPTS)/3,fps=25,trim=0:1,setpts=PTS-STARTPTS[a2];
 [3:v]setpts=PTS-STARTPTS,fps=25[a3];
 [a0][a1][a2][a3]concat=n=4:v=1:a=0,scale=1080:1920,setsar=1,eq=saturation=0:contrast=1.12:brightness=-0.04[bw];
 [4:v]setpts=(PTS-STARTPTS)*1.31,fps=25,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,trim=0:6.8,setpts=PTS-STARTPTS[tr];
 [bw][tr]concat=n=2:v=1:a=0,format=yuv420p[bg];
 [bg][5:v]overlay=0:0:format=auto,format=yuv420p[v];
 [6:a]atrim=0:11.8,asetpts=PTS-STARTPTS,volume=0.55,afade=t=in:d=0.2,afade=t=out:st=10.9:d=0.9[m];
 $VF ${VL}amix=inputs=$i:normalize=0,volume=1.6[vo];
 [8:a]volume=0.8,adelay=200|200[rb];
 [9:a]volume=0.5,asplit=5[w0][w1][w2][w3][w4];
 [w1]adelay=1000|1000[x1];[w2]adelay=2000|2000[x2];[w3]adelay=3000|3000[x3];[w4]adelay=4000|4000[x4];
 [m][vo][rb][w0][x1][x2][x3][x4]amix=inputs=8:normalize=0,atrim=0:11.8,alimiter=limit=0.95[au]" \
 -map "[v]" -map "[au]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart R072d.mp4
ffmpeg -y -loglevel error -ss 0.3 -i R072d.mp4 -frames:v 1 -q:v 3 cover.jpg
