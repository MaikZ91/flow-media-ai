# beat .3947 s: B=3.158 C=5.526 D=8.289 E=10.657 end=14.209
ffmpeg -v error -y -ss 65.267 -i mus/680.mp3 -ss 27.6 -i sfx/rev.mp3 -ss 1.35 -i sfx/go.mp3 -ss 10 -i sfx/rain.mp3 -i sfx/boom.mp3 -filter_complex "
[0]atrim=0:14.209,volume=1.5,volume='if(between(t,3.158,5.526),0.45,1)':eval=frame[m];
[1]atrim=0:3.15,volume=2.2,afade=t=out:st=2.9:d=0.25[r];
[2]atrim=0:6.2,volume=3.4,afade=t=in:d=0.05,afade=t=out:st=4.6:d=1.6,adelay=5450:all=1[g];
[3]atrim=0:14.209,volume=0.5[n];
[4]asplit=3[b1][b2][b3];[b1]volume=1.1[c1];[b2]adelay=3158:all=1,volume=1.1[c2];[b3]adelay=10657:all=1,volume=0.9[c3];
[m][r][g][n][c1][c2][c3]amix=inputs=7:normalize=0:duration=longest,atrim=0:14.209,afade=t=out:st=13.9:d=0.3,loudnorm=I=-13:TP=-1.2:LRA=9,aresample=48000" ton.wav
