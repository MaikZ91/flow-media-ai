#!/bin/bash
# Builds R076.mp4: Higgsfield hologram intro + stage frames (render.js) + ad audio (R072e voice-over) at the start + Mixkit "Digital Clouds".
set -e; cd "$(dirname "$0")"; [ -d frames ] || node render.js
ffmpeg -y -loglevel error -framerate 25 -i frames/f%04d.jpg -i ../../R072d-5-tage-holo-strecke/R072d.mp4 -ss 30 -i ../../../musik/frei/digital-clouds.mp3 \
 -filter_complex "[1:a]atrim=0:4.3,afade=t=out:st=3.9:d=0.4,volume=1.1,adelay=3000:all=1[ad];
 [2:a]atrim=0:27.8,asetpts=PTS-STARTPTS,volume='if(between(t,3,7.2),0.2,0.85)':eval=frame,afade=t=out:st=26.6:d=1.2[mu];
 [ad][mu]amix=inputs=2:normalize=0:duration=longest,atrim=0:27.8,alimiter=limit=0.95[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -vf "scale=1080:1920" -c:a aac -b:a 192k -movflags +faststart ../R076.mp4
ffmpeg -y -loglevel error -ss 0.3 -i ../R076.mp4 -frames:v 1 -q:v 3 ../cover.jpg
