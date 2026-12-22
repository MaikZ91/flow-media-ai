set -e
V='scale=1080:1920:flags=lanczos,unsharp=5:5:0.5'
ffmpeg -v error -y -framerate 30 -i fin/%04d.jpg -framerate 30 -loop 1 -t 3.8 -i still.jpg -loop 1 -t 10 -i x1.png -loop 1 -t 10 -i x2.png -loop 1 -t 10 -i x3.png -i ton.wav -filter_complex "
[0]$V,setsar=1,fps=30[a];[1]scale=2160:3840:flags=lanczos,zoompan=z='1+0.00045*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1080x1920:fps=30,setsar=1[b];
[a][b]xfade=transition=fade:duration=0.3:offset=6.7,trim=0:10,format=yuv420p[v];
[2]format=rgba,fade=out:st=1.75:d=0.2:alpha=1[t1];[3]format=rgba,fade=in:st=2.2:d=0.2:alpha=1,fade=out:st=4.0:d=0.25:alpha=1[t2];[4]format=rgba,fade=in:st=7.35:d=0.3:alpha=1[t3];
[v][t1]overlay=shortest=0[p];[p][t2]overlay[q];[q][t3]overlay,eq=saturation=1.05,format=yuv420p[o]" -map "[o]" -map 5:a -t 10 -r 30 -c:v libx264 -preset medium -crf 17 -maxrate 14M -bufsize 20M -c:a aac -b:a 256k -movflags +faststart R093.mp4
ls -la R093.mp4
