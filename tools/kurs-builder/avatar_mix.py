#!/usr/bin/env python3
"""Lesson video with Maik's HeyGen avatar (Maik, 04.12.2026): the avatar clip (green background) supplies
voice + picture; scene boundaries come from word timestamps (faster-whisper); the course animation is
rendered to the avatar's timing and the keyed avatar is laid on top, alternating big (right) and small (circle).
Usage: python3 avatar_mix.py <kurs-id> <vid> <avatar.mp4> <out.mp4>   (vid: L00, L01, ...)"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from inhalte import KURSE
kid, vid, av, out = sys.argv[1:5]
k = KURSE[kid]
if vid == "L00": scenes = k["intro"]["scenes"]
else:  # same scenes as build.py, including the closing task scene
    l = k["lektionen"][int(vid[1:]) - 1]
    scenes = l["scenes"] + [{"k": "title", "kicker": f"Lektion {int(vid[1:]):02d} · Deine Aufgabe", "h": "Jetzt *du.*", "say": "Deine Aufgabe: " + l["aufgabe"], "size": None, "pic": False}]
CROP = os.environ.get("AV_CROP")  # "w:h:x:y": clip without green screen (Video Agent: avatar on white, HeyGen mark below) -> AI cutout
if CROP: scenes = [{**s, "pic": False} for s in scenes]  # the cutout replaces the title photo
CACHE = os.path.join(HERE, ".cache"); os.makedirs(CACHE, exist_ok=True)
# 1) words with timestamps
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
import numpy as np  # decode with ffmpeg: newer PyAV versions break faster-whisper's own decoder
pcm = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", av, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"]), np.int16).astype(np.float32) / 32768
segs, _ = m.transcribe(pcm, language="de", word_timestamps=True)
words = [w for s in segs for w in s.words]
total = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", av]).decode())
# 2) scene starts: first word of each scene's say, searched in order
norm = lambda x: "".join(c for c in x.lower() if c.isalnum())
starts, i = [0.0], 0
for s in scenes[1:]:
    first = norm(s["say"].split()[0])
    j = next((x for x in range(i, len(words)) if norm(words[x].word) == first), None)
    if j is None:  # Whisper mishears ("Merk" -> "Merkt"): fall back to the 4-letter prefix
        j = next((x for x in range(i, len(words)) if len(first) >= 4 and norm(words[x].word)[:4] == first[:4]), None)
    if j is None: sys.exit(f"Szenenstart nicht gefunden: {s['say'][:40]}")
    i = j
    starts.append(max(0.0, words[i].start - 0.15)); i += 1
starts.append(total)
sc = [{**s, "say": s["say"].replace(" von Maik", ""), "start": round(starts[j], 2), "dur": round(starts[j + 1] - starts[j], 2)} for j, s in enumerate(scenes)]
crumb = f"Kurs {k['nr']} · Intro" if vid == "L00" else f"Kurs {k['nr']} · Lektion {int(vid[1:]):02d}"
data = os.path.join(CACHE, f"av-{kid}-{vid}.json"); json.dump({"crumb": crumb, "scenes": sc, "total": round(total, 2)}, open(data, "w"), ensure_ascii=False)
aud = os.path.join(CACHE, f"av-{kid}-{vid}.m4a")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", av, "-vn", "-af", "highpass=f=80,loudnorm=I=-16:TP=-1.5", "-c:a", "aac", "-b:a", "128k", aud], check=True)
bg = os.path.join(CACHE, f"av-{kid}-{vid}-bg.mp4"); jpg = out[:-4] + ".jpg"
subprocess.run(["node", os.path.join(HERE, "render.js"), data, aud, bg, jpg, "25", str(sc[0]["dur"] - 0.6)], check=True)
# 3) layout per scene: big on first and last scene and on 'title'/'stamp', otherwise small circle
big = [j == 0 or j == len(sc) - 1 or s["k"] in ("title", "stamp") for j, s in enumerate(sc)]
if CROP: big = [j == 0 for j in range(len(sc))]  # cutout would cover later headlines
expr_big = "+".join(f"between(t,{s['start']},{s['start']+s['dur']})" for s, b in zip(sc, big) if b) or "0"
inputs = ["-i", bg, "-i", av]
if CROP:
    cw, ch = map(int, CROP.split(":")[:2]); q = min(cw, ch)
    matte = os.path.join(CACHE, f"av-{kid}-{vid}-matte.mp4")
    subprocess.run([sys.executable, os.path.join(HERE, "avatar_matte.py"), av, matte, CROP], check=True); inputs += ["-i", matte]
    key = f"[1:v]fps=25,crop={CROP},format=rgba[c];[2:v]fps=25,format=gray[m];[c][m]alphamerge,format=yuva420p,split[ka][kb];"
    bigv = "[ka]scale=470:-2,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='alpha(X,Y)*min(1,(H-Y)/70)'[big];"  # free-standing, soft bottom edge
    small = f"[kb]crop={q}:{q}:({cw}-{q})/2:0,scale=210:210[sc];color=c=0x1c1c1c:s=210x210:d={total}[dk];[dk][sc]overlay,"
else:
    key = "[1:v]fps=25,chromakey=0x00FF00:0.16:0.06,despill=green,format=yuva420p,split[ka][kb];"
    bigv = "[ka]scale=-2:800,crop=520:800:(iw-520)/2:0[big];"           # right column, full height
    small = "[kb]crop=iw:iw:0:ih*0.06,"
small += "scale=210:210,format=yuva420p,geq=lum='lum(X,Y)':cb='cb(X,Y)':cr='cr(X,Y)':a='if(lte(hypot(X-105,Y-105),103),alpha(X,Y),0)'[sm];"
ring = f"color=c=white:s=218x218:d={total},format=yuva420p,geq=lum='lum(X,Y)':cb=128:cr=128:a='if(between(hypot(X-109,Y-109),103,109),255,0)'[ring];"
comp = (f"[0:v][big]overlay={'W-w-40' if CROP else 'W-w-10'}:{'H-h-112' if CROP else 0}:enable='{expr_big}'[v1];"
        f"[v1][ring]overlay=W-w-34:H-h-96:enable='not({expr_big})'[v2];"
        f"[v2][sm]overlay=W-w-38:H-h-100:enable='not({expr_big})',"
        f"drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf:text='KI-Avatar mit Maiks Stimme':fontsize=13:fontcolor=white@0.7:x=w-tw-24:y=18[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", key + bigv + small + ring + comp,
                "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-crf", "24", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", out], check=True)
print("✓", out, f"{total:.1f}s", [(s["k"], s["start"], b) for s, b in zip(sc, big)])
