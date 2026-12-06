#!/bin/bash
# Builds R077.mp4: stage.html frames (render.js) + MZ.9 "Independence 2.1" from 3 s.
set -e; cd "$(dirname "$0")"; [ -d frames ] || node render.js
ffmpeg -y -loglevel error -framerate 25 -i frames/f%04d.jpg -ss 3 -i ../../../musik/eigene/mz9_independence-2-1.m4a \
 -filter_complex "[1:a]atrim=0:16,asetpts=PTS-STARTPTS,afade=t=out:st=15:d=1,loudnorm=I=-14:TP=-1.5[a]" \
 -map 0:v -map "[a]" -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -vf "scale=1080:1920" -c:a aac -b:a 192k -movflags +faststart -shortest ../R077.mp4
ffmpeg -y -loglevel error -ss 1.6 -i ../R077.mp4 -frames:v 1 -q:v 3 ../cover.jpg
