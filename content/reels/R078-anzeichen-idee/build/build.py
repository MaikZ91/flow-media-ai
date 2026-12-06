"""R078 · Challenge Tag 11/31: 5 Anzeichen, dass deine Idee zu lange in deinem Kopf wohnt.
B-Roll aus Maiks echten Fotos (content/personal), Ken Burns, Schnitte auf Beat (MZ.9 DFfIfN, 143,6 BPM)."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

R = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(R, "../../../.."))
P = os.path.join(ROOT, "content/personal"); W, H, FPS = 1080, 1920, 30
OSW = os.path.join(ROOT, "content/reels/R028-community-update/fonts/Oswald700.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; INTERB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
BLUE, WHITE, GREY = (47, 91, 255), (255, 255, 255), (170, 170, 170)
MUSIC = os.path.join(ROOT, "content/musik/eigene/mz9_track_DFfIfN.m4a"); MSTART = 3.158; BEAT = 60 / 143.6
HOOK = ["5 ANZEICHEN,", "DASS DEINE IDEE", "ZU LANGE IN", "DEINEM KOPF WOHNT."]
SIGNS = [("selfie-nah.jpg", 0.35, None),
         ("muenster-prinzipalmarkt-nacht.jpg", 0.40, "Du erzählst seit Monaten davon.\nGebaut ist noch nichts."),
         ("cafe-weinglas.jpg", 0.35, "Du sammelst Tutorials,\nstatt anzufangen."),
         ("restaurant-essen.jpg", 0.35, "Du wartest auf den\nperfekten Zeitpunkt."),
         ("strand-sonnenbrille.jpg", 0.35, "Du denkst: „Dafür muss ich\nerst programmieren lernen.“"),
         ("restaurant-lachen.jpg", 0.35, "Du hast bis hierhin\ngeschaut.")]
SEG = 4 * BEAT; END = 2.8

def f(p, s): return ImageFont.truetype(p, s)
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def cover(im, z, cy):
    iw, ih = im.size; s = max(W / iw, H / ih) * z; nw, nh = int(iw * s) + 1, int(ih * s) + 1
    im = im.resize((nw, nh), Image.LANCZOS); x = (nw - W) // 2; y = int((nh - H) * cy)
    return im.crop((x, y, x + W, y + H))

def main(out):
    fo = f(OSW, 112); fn = f(OSW, 200); ft = f(INTERB, 60); fs = f(INTER, 34); fe = f(OSW, 130)
    shade = Image.new("L", (1, H)); [shade.putpixel((0, y), int(235 * max(0, 1 - y / 1100) ** 0.8)) for y in range(H)]
    shade = shade.resize((W, H)); dark = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dark.putalpha(shade)
    imgs = []
    for name, cy, _ in SIGNS:
        im = Image.open(os.path.join(P, name)).convert("RGB")
        im = ImageEnhance.Color(im).enhance(0.15); im = ImageEnhance.Contrast(im).enhance(1.1)
        imgs.append([cover(im, 1.0 + 0.08 * k / 30, cy).convert("RGBA") for k in range(31)])
    t_end = len(SIGNS) * SEG; total = int((t_end + END) * FPS); tmp = tempfile.mkdtemp()
    for i in range(total):
        t = i / FPS
        if t < t_end:
            k = min(len(SIGNS) - 1, int(t / SEG)); u = t - k * SEG
            base = imgs[k][min(30, int(u / SEG * 30))].copy(); base.alpha_composite(dark); d = ImageDraw.Draw(base)
            d.text((70, 110), "FLOW MEDIA AI", font=fs, fill=GREY)
            if k == 0:
                for j, line in enumerate(HOOK):
                    d.text((66, 200 + j * 122), line, font=fo, fill=BLUE if j == 0 else WHITE)
            else:
                a = ease(u / 0.18); low = SIGNS[k][0] == "restaurant-essen.jpg"
                y0 = (1020 if low else 200) + int((1 - a) * 40)
                if low:
                    d.rounded_rectangle((40, y0 - 20, 1040, y0 + 430), radius=30, fill=(0, 0, 0, int(190 * a)))
                d.text((60, y0), f"0{k}", font=fn, fill=BLUE + (int(255 * a),))
                for j, line in enumerate(SIGNS[k][2].split("\n")):
                    d.text((70, y0 + 250 + j * 78), line, font=ft, fill=WHITE + (int(255 * a),))
                d.text((70, 1480 if SIGNS[k][0] == "restaurant-essen.jpg" else 1400), f"{k} / 5", font=fs, fill=GREY)
            if k > 0 and u < 0.05:
                base.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(150 * (1 - u / 0.05)))))
        else:
            u = t - t_end; base = Image.new("RGBA", (W, H), (11, 11, 11, 255)); d = ImageDraw.Draw(base)
            a = ease(u / 0.3); b = ease((u - 0.6) / 0.3)
            d.text((70, 110), "FLOW MEDIA AI", font=fs, fill=GREY)
            for j, line in enumerate(["ZEIT, SIE", "RAUSZUHOLEN."]):
                d.text((66, 520 + j * 145), line, font=fe, fill=(BLUE if j else WHITE) + (int(255 * a),))
            d.text((70, 880), "Auflösung in der Caption.", font=ft, fill=WHITE + (int(255 * b),))
            d.text((70, 980), "Komm in den Flow.", font=ft, fill=GREY + (int(255 * b),))
        base.convert("RGB").save(os.path.join(tmp, f"f{i:04d}.png"), compress_level=1)
    dur = total / FPS
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.png"),
                    "-ss", f"{MSTART}", "-i", MUSIC, "-t", f"{dur:.3f}", "-filter_complex",
                    f"[1:a]afade=t=out:st={dur-1:.2f}:d=1,loudnorm=I=-14:TP=-1.5[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(out, round(dur, 2))

main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, "../R078.mp4"))
