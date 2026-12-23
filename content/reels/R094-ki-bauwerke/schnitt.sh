set -e
ffmpeg -v error -y -framerate 24 -i fin/%04d.jpg -framerate 24 -i ov/%04d.png -i ton.wav -filter_complex "[0]scale=1080:1920:flags=lanczos,unsharp=5:5:0.7,eq=contrast=1.05:saturation=1.12[a];[a][1]overlay,format=yuv420p[o]" -map "[o]" -map 2:a -t 15 -r 24 -c:v libx264 -preset medium -crf 17 -maxrate 10M -bufsize 14M -c:a aac -b:a 256k -movflags +faststart R094.mp4
