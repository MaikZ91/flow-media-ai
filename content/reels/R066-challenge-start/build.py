"""R066 · Ankündigung 7 Days AI Challenge (Start 30.11.): Maiks Selfie-Video (480×360, quer) im Flow-Rahmen.
Headlines je Abschnitt, Wort-für-Wort-Untertitel (Whisper medium, words.json), Punch-ins, CTA „Link in der Bio“."""
import json, subprocess, pathlib, html
D = pathlib.Path(__file__).parent
W = json.load(open(D / "words.json"))
# Bindestrich-Teile an das vorige Wort hängen
words = []
for a, b, t in W:
    if t.startswith("-") and words: words[-1][1] = b; words[-1][2] += t
    else: words.append([a, b, t])
DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(D / "raw.mov")]))
# Phrasen: Umbruch bei Satzzeichen oder nach 3 Wörtern
phr, cur = [], []
for i, w in enumerate(words):
    cur.append(i)
    if w[2][-1] in ".,!?" or len(cur) == 3: phr.append(cur); cur = []
if cur: phr.append(cur)
SEC = [(0, "7 Days AI Challenge", "Morgen <span>geht's los.</span>"),
       (4.3, "In 7 Tagen", "Nächstes <span>Level.</span>"),
       (12.2, "Jeden Tag", "15 Minuten.<br><span>1 Projekt.</span>"),
       (19.6, "Anmeldung", "Nur noch <span>heute.</span>"),
       (28.9, "Ab morgen früh", "Lass es uns <span>rocken.</span>")]
CTA_FROM = 19.6
VY, VW, VH = 560, 1000, 750
CSS = """*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;overflow:hidden;color:#fff;font-family:Inter,sans-serif}
.logo{position:absolute;left:70px;top:150px;height:38px}
.k{position:absolute;left:70px;top:212px;font:700 38px Montserrat;text-transform:uppercase;letter-spacing:.05em;color:rgba(255,255,255,.85)}
h1{position:absolute;left:70px;right:60px;top:258px;font:700 92px/1.32 Oswald;text-transform:uppercase}h1 span{background:#2F5BFF;padding:.02em .12em 0;border-radius:6px;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.frame{position:absolute;left:40px;top:%dpx;width:1000px;height:750px;border:4px solid #fff;border-radius:28px}
.sub{position:absolute;left:60px;right:60px;top:1350px;text-align:center;font:800 64px/1.25 Inter;text-shadow:0 3px 18px rgba(0,0,0,.6)}
.sub b{background:#2F5BFF;border-radius:10px;padding:0 .14em}
.cta{position:absolute;left:0;right:0;top:1478px;text-align:center}
.cta span{display:inline-block;background:#fff;color:#0A0A0A;font:700 44px Oswald;text-transform:uppercase;letter-spacing:.02em;padding:16px 34px;border-radius:999px}
.cta small{display:block;font:600 32px Inter;color:rgba(255,255,255,.85);margin-top:14px}""" % (VY - 4)
def page(t, pi, wi):
    s = [x for x in SEC if x[0] <= t + 1e-6][-1]
    sub = ""
    if pi is not None:
        sub = " ".join(f"<b>{html.escape(words[i][2])}</b>" if i == wi else html.escape(words[i][2]) for i in phr[pi])
    cta = '<div class="cta"><span>Link in der Bio · ab 29 €</span><small>Anmeldung nur noch bis heute Abend</small></div>' if t >= CTA_FROM else ""
    return f'<img class="logo" src="logo_flow.png"><div class="k">{s[1]}</div><h1>{s[2]}</h1><div class="frame"></div><div class="sub">{sub}</div>{cta}'
# Zeitpunkte, an denen sich etwas ändert
ev = sorted(set([0.0] + [w[0] for w in words] + [w[1] for w in words] + [s[0] for s in SEC] + [CTA_FROM]))
ev = [e for e in ev if e < DUR]
def state(t):
    wi = next((i for i, w in enumerate(words) if w[0] <= t < max(w[1], (words[i+1][0] if i + 1 < len(words) else w[1]))), None)
    if wi is None:  # kurze Pause: letzte Phrase stehen lassen, wenn < 0,6 s her
        prev = [i for i, w in enumerate(words) if w[1] <= t]
        if prev and t - words[prev[-1]][1] < 0.6: wi = prev[-1]
    pi = next((k for k, p in enumerate(phr) if wi in p), None) if wi is not None else None
    return (pi, wi if (wi is not None and words[wi][0] <= t) else None)
from playwright.sync_api import sync_playwright
frames, last = [], None
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    head = f'<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@700&family=Montserrat:wght@700&family=Inter:wght@600;800&display=swap" rel="stylesheet"><style>{CSS}</style></head><body>'
    (D / "ui").mkdir(exist_ok=True)
    for t in ev:
        st = state(t + 0.001); key = (st, [x for x in SEC if x[0] <= t + 1e-6][-1][0], t >= CTA_FROM)
        if key == last: continue
        last = key; n = len(frames)
        f = D / "_u.html"; f.write_text(head + page(t, *st) + "</body></html>", encoding="utf-8")
        pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(250 if n else 1200)
        pg.screenshot(path=str(D / "ui" / f"{n:04d}.png"), omit_background=True); frames.append((t, n))
    b.close(); (D / "_u.html").unlink()
with open(D / "ui.txt", "w") as f:
    for k, (t, n) in enumerate(frames):
        end = frames[k + 1][0] if k + 1 < len(frames) else DUR
        f.write(f"file 'ui/{n:04d}.png'\nduration {max(end - t, 0.034):.3f}\n")
    f.write(f"file 'ui/{frames[-1][1]:04d}.png'\n")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(D / "ui.txt"), "-vf", "fps=30,format=rgba", "-c:v", "qtrle", str(D / "_ui.mov")], check=True)
# Maske für runde Ecken
from PIL import Image, ImageDraw
m = Image.new("L", (VW, VH), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, VW - 1, VH - 1), 24, fill=255); m.save(D / "_mask.png")
# Punch-ins (Zoom 1,0 → 1,12) an Schlüsselstellen
P = [(2.3, 4.2), (16.4, 19.0), (20.2, 22.0), (37.0, 39.2)]
z = "+".join(f"0.12*between(t,{a},{b})" for a, b in P)
fc = (f"[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:2,eq=brightness=-0.32,fps=30,format=yuv420p[bg];"
      f"[0:v]fps=30,scale=w='{VW}*(1+{z})':h='{VH}*(1+{z})':eval=frame:flags=lanczos,crop={VW}:{VH},format=rgba[v];"
      f"[2:v]format=gray[mk];[v][mk]alphamerge[vr];"
      f"[bg][vr]overlay=40:{VY}[a];[a][1:v]overlay=0:0,format=yuv420p[out];"
      f"[0:a]highpass=f=80,acompressor=threshold=-18dB:ratio=3:makeup=4,loudnorm=I=-15:TP=-1.5:LRA=11[au]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(D / "raw.mov"), "-i", str(D / "_ui.mov"), "-loop", "1", "-i", str(D / "_mask.png"),
    "-filter_complex", fc, "-map", "[out]", "-map", "[au]", "-t", f"{DUR:.2f}", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
    "-crf", "19", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(D / "R066.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.2", "-i", str(D / "R066.mp4"), "-frames:v", "1", str(D / "cover.jpg")], check=True)
for p in ["_ui.mov", "_mask.png", "ui.txt"]: (D / p).unlink()
import shutil; shutil.rmtree(D / "ui")
print("ok", len(frames), "states", round(DUR, 1))
