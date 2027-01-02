import subprocess
B=.40633;D=15.033
subprocess.run(['ffmpeg','-v','error','-y','-ss','27.947','-t',str(D),'-i','m357.mp3','-af',f'afade=t=in:d=0.01,afade=t=out:st={D-.5}:d=0.5,volume=-1.5dB,aresample=48000,alimiter=limit=0.8:level=0','ton.wav'],check=True)
