"""R068 · Werbespot „Ideen werden real“ (15 s, MAGI-2). Storyboard: gpt_image_2_6 high (storyboard.png) aus Maiks Fotos,
Video: MAGI-2 15 s mit Storyboard + 2 Maik-Referenzen (magi_raw.mp4). Endkarte: Logo + Claim, weich eingeblendet auf der blauen Linie."""
import subprocess, pathlib
D = pathlib.Path(__file__).parent
DUR = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(D / "magi_raw.mp4")]))
END = DUR - 2.4  # Endkarte ab hier
H = """<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Oswald:wght@500;700&family=Inter:wght@500&display=swap" rel="stylesheet"><style>
*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent}body{width:1080px;height:1920px;position:relative;color:#fff}
.top{position:absolute;left:0;right:0;top:700px;text-align:center}.top img{height:64px}
.cl{position:absolute;left:0;right:0;top:1030px;text-align:center;font:700 70px/1.25 Oswald;text-transform:uppercase;letter-spacing:.01em}
.cl span{color:#2F5BFF}.s{position:absolute;left:0;right:0;top:1230px;text-align:center;font:500 34px Inter;letter-spacing:.32em;text-transform:uppercase;color:rgba(255,255,255,.7)}
</style></head><body><div class="top"><img src="logo_flow.png"></div><div class="cl">Viele Ideen?<br><span>Mach sie mit KI real.</span></div><div class="s">We build your ideas</div></body></html>"""
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    b = pw.chromium.launch(executable_path="/opt/pw-browsers/chromium"); pg = b.new_page(viewport={"width": 1080, "height": 1920})
    f = D / "_e.html"; f.write_text(H, encoding="utf-8"); pg.goto(f.resolve().as_uri()); pg.wait_for_timeout(1300)
    pg.screenshot(path=str(D / "endcard.png"), omit_background=True); b.close(); f.unlink()
fc = (f"[0:v]fps=30,scale=1080:1920,setsar=1,format=yuv420p[v];"
      f"[1:v]format=rgba,fade=t=in:st={END}:d=0.6:alpha=1[e];[v][e]overlay=0:0:enable='gte(t,{END})',format=yuv420p[out];"
      f"[0:a]afade=t=out:st={DUR-0.6}:d=0.6[a]")
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(D / "magi_raw.mp4"), "-loop", "1", "-t", f"{DUR}", "-i", str(D / "endcard.png"),
                "-filter_complex", fc, "-map", "[out]", "-map", "[a]", "-t", f"{DUR:.2f}", "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
                "-crf", "17", "-preset", "slow", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", str(D / "R068.mp4")], check=True)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", "1.0", "-i", str(D / "R068.mp4"), "-frames:v", "1", str(D / "cover.jpg")], check=True)
print("ok", round(DUR, 2))
