"""R079 · Bertrand · Die Nikolausfolge (programmierter Sketch, ohne Video-KI).
Maiks echtes Foto + Bertrand-Standbild (aus Maiks KI-Clip, Wasserzeichen weggeschnitten), Untertitel, Emoji-Stiefel.
Musik: Mixkit "Upbeat Jazz" ab 20,271 s (~110 BPM)."""
import os, subprocess, sys, tempfile, math
from PIL import ImageOps, Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

B = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(B, "../../../.."))
W, H, FPS = 1080, 1920, 30
OSW = os.path.join(B, "Oswald700.ttf"); INT = os.path.join(B, "Inter600.ttf"); MON = os.path.join(B, "Montserrat600.ttf")
EMO = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
MUSIC = os.path.join(ROOT, "content/musik/frei/upbeat-jazz.mp3"); MSTART = 20.271
BLUE, WHITE, YEL, BG = (47, 91, 255), (255, 255, 255), (255, 210, 0), (11, 11, 11)
# (start, ende, szene, sprecher, text)
SC = [(0.0, 2.8, "maik", "MAIK", "Bertrand, füll mir den Stiefel.\nMit Ideen für mein Business."),
      (2.8, 5.0, "bert", "BERTRAND", "Läuft."),
      (5.0, 8.3, "stiefel", None, None),
      (8.3, 10.3, "maik2", "MAIK", "Ich meinte IDEEN."),
      (10.3, 12.6, "bert2", "BERTRAND", "Hast du nicht gesagt."),
      (12.6, 16.0, "ende", None, None)]

def F(p, s): return ImageFont.truetype(p, s)
def ease(t): t = max(0, min(1, t)); return 1 - (1 - t) ** 3
def cover(im, w, h, z=1.0, cx=0.5, cy=0.5):
    iw, ih = im.size; s = max(w / iw, h / ih) * z; nw, nh = int(iw * s) + 1, int(ih * s) + 1
    im = im.resize((nw, nh), Image.LANCZOS); x = int((nw - w) * cx); y = int((nh - h) * cy)
    return im.crop((x, y, x + w, y + h))
def emoji(ch, size):
    f = ImageFont.truetype(EMO, 109); im = Image.new("RGBA", (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    return im.crop(im.getbbox()).resize((size, int(size * im.getbbox()[3] / max(1, im.getbbox()[2]))), Image.LANCZOS)

def subtitle(base, who, txt, a, y=1180):
    d = ImageDraw.Draw(base); ft = F(INT, 54); fn = F(MON, 30)
    lines = txt.split("\n"); lw = max(d.textlength(l, font=ft) for l in lines)
    bx0, by0 = 70, y; bx1 = bx0 + lw + 80; by1 = by0 + 60 + 70 * len(lines) + 20
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((bx0, by0, bx1, by1), radius=26, fill=(0, 0, 0, int(200 * a)))
    tagc = YEL if who == "BERTRAND" else WHITE
    tw = ld.textlength(who, font=fn) + 40
    ld.rounded_rectangle((bx0 + 30, by0 - 26, bx0 + 30 + tw, by0 + 26), radius=12, fill=tagc + (int(255 * a),))
    ld.text((bx0 + 50, by0 - 18), who, font=fn, fill=(0, 0, 0, int(255 * a)))
    for j, l in enumerate(lines):
        ld.text((bx0 + 40, by0 + 50 + j * 70), l, font=ft, fill=WHITE + (int(255 * a),))
    base.alpha_composite(lay)

def main(out):
    maik = ImageOps.exif_transpose(Image.open(os.path.join(B, "maik_tee.jpg"))).convert("RGB")
    print("maik", maik.size)
    maik = maik.crop((480, 0, 1560, 1500))   # Gesicht + Tasse
    bert = Image.open(os.path.join(B, "bertrand.jpg")).convert("RGB")
    boot = emoji("👢", 430); nana = emoji("🍌", 150); santa = emoji("🎅", 120)
    fh = F(OSW, 120); fs = F(MON, 30); fbig = F(OSW, 150); fe = F(OSW, 104); fi = F(INT, 46); fsm = F(INT, 34)
    total = int(SC[-1][1] * FPS); tmp = tempfile.mkdtemp()
    for i in range(total):
        t = i / FPS
        k = next(j for j, s in enumerate(SC) if s[0] <= t < s[1] or j == len(SC) - 1 and t >= s[0])
        s0, s1, kind, who, txt = SC[k]; u = t - s0; L = s1 - s0
        base = Image.new("RGBA", (W, H), BG + (255,)); d = ImageDraw.Draw(base)
        if kind in ("maik", "maik2"):
            z = 1.0 + 0.10 * u / L if kind == "maik" else 1.25 + 0.15 * ease(u / 0.4)
            base.paste(cover(maik, W, H, z, 0.5, 0.35 if kind == "maik" else 0.3), (0, 0))
        elif kind in ("bert", "bert2"):
            z = 1.05 + 0.05 * u / L if kind == "bert" else 1.3 + 0.1 * ease(u / 0.3)
            sh = int(6 * math.sin(t * 40)) if kind == "bert" and u > 0.4 else 0
            base.paste(cover(bert, W, H, z, 0.5, 0.35 if kind == "bert" else 0.28), (sh, 0))
        if kind in ("maik", "maik2", "bert", "bert2"):
            top = Image.new("RGBA", (W, 420), (0, 0, 0, 0)); g = Image.linear_gradient("L").rotate(180).resize((W, 420))
            top.putalpha(g.point(lambda v: int(v * 0.75))); base.alpha_composite(top, (0, 0)); d = ImageDraw.Draw(base)
            d.text((70, 90), "BERTRAND · DIE NIKOLAUSFOLGE", font=fs, fill=WHITE)
            if kind == "maik":
                d.text((66, 150), "HEUTE IST", font=fh, fill=WHITE); d.text((66, 270), "NIKOLAUS.", font=fh, fill=BLUE)
            if kind == "bert" and u > 0.5:
                dots = "." * (1 + int(u * 4) % 3)
                d.text((70, 1020), "Bertrand denkt nach" + dots, font=fsm, fill=YEL)
            subtitle(base, who, txt, ease(u / 0.2))
            if u < 0.05 and k > 0:
                base.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(160 * (1 - u / 0.05)))))
        elif kind == "stiefel":
            d.text((70, 90), "BERTRAND · DIE NIKOLAUSFOLGE", font=fs, fill=WHITE)
            d.text((66, 170), "ERGEBNIS:", font=fh, fill=WHITE)
            n = min(12, int(u / 0.2) + 1)
            # Bananen fliegen in den Stiefel, Stapel wächst
            bx, by = 325, 980
            for j in range(n):
                tj = u - j * 0.2; a = ease(tj / 0.18)
                col, row = j % 4, j // 4
                x = 250 + col * 150 + (row % 2) * 40; y = int(900 - row * 95 - (1 - a) * 500)
                b = nana.rotate((j * 37) % 60 - 30, expand=True, resample=Image.BICUBIC)
                base.alpha_composite(b, (x, y))
            base.alpha_composite(boot, (bx, by))
            d.text((70, 1460), (f"{n} BANANEN." if n > 1 else "1 BANANE."), font=fbig, fill=YEL)
            if u > 2.6:
                d.text((70, 1640), "Ideen: 0", font=fi, fill=(170, 170, 170))
        else:  # Ende
            a = ease(u / 0.3); b = ease((u - 0.6) / 0.3); c = ease((u - 1.2) / 0.3)
            d.text((70, 90), "BERTRAND · DIE NIKOLAUSFOLGE", font=fs, fill=WHITE)
            d.text((66, 360), "KI LIEFERT,", font=fe, fill=WHITE + (int(255 * a),))
            d.text((66, 470), "WAS DU FRAGST.", font=fe, fill=WHITE + (int(255 * a),))
            d.text((66, 610), "NICHT, WAS", font=fe, fill=BLUE + (int(255 * b),))
            d.text((66, 720), "DU MEINST.", font=fe, fill=BLUE + (int(255 * b),))
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
            for j, l in enumerate(["Wie du richtig fragst: kostenlose", "5-Tage-KI-Challenge, ab morgen.", "Link in der Bio."]):
                ld.text((70, 920 + j * 64), l, font=fi, fill=WHITE + (int(255 * c),))
            ld.text((70, 1170), "Frohen Nikolaus.", font=fi, fill=(170, 170, 170, int(255 * c)))
            ld.text((70, 1250), "Bertrand ist KI-generiert.", font=fsm, fill=(120, 120, 120, int(255 * c)))
            base.alpha_composite(lay); base.alpha_composite(santa.copy(), (820, 1150)) if c > 0.5 else None
        base.convert("RGB").save(os.path.join(tmp, f"f{i:04d}.png"), compress_level=1)
    dur = total / FPS
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-i", os.path.join(tmp, "f%04d.png"),
                    "-ss", str(MSTART), "-i", MUSIC, "-t", f"{dur:.3f}", "-filter_complex",
                    f"[1:a]afade=t=out:st={dur-1.2:.2f}:d=1.2,loudnorm=I=-14:TP=-1.5[a]", "-map", "0:v", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], check=True)
    print(out, round(dur, 2))

main(sys.argv[1] if len(sys.argv) > 1 else os.path.join(B, "../R079.mp4"))
