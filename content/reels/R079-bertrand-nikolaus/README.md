# R079 · Bertrand · Die Nikolausfolge (Zeichentrick aus Code)

06.12.2026 · 18 s · v3 im klassischen Zeichentrick-Stil der 30er (Rubber Hose), nach Maiks Feedback zu v2 („gib dir mehr Mühe … Mickey-Maus-Style“). Keine Disney-Figur, nur Maik und Bertrand als eigene Figuren. Komplett programmiert, ohne Video-KI und ohne Credits: SVG in `anim/cartoon.html` (`draw(t)`), Bild für Bild mit Playwright gerendert (`anim/render_c.js`, 25 fps), Filmkorn + Flackern und Musik per ffmpeg. v2 (flacher Stil) liegt noch als `anim/stage.html`.

Stil: dicke schwarze Konturen, Kuchenstück-Augen, weiße Handschuhe, Gummi-Arme, Wippen im Takt (110 BPM), Squash & Stretch, Titelkarte mit Sonnenstrahlen, Iris-Blende mit Zwinkern, Vignette.

Story: Titel „BERTRAND in DIE NIKOLAUSFOLGE“ → Maik kommt rein: „Bertrand, füll mir den Stiefel! Mit Ideen fürs Business!“ → Bertrand knackt die Finger: „Läuft.“, tippt mit Wisch-Handschuhen, Laptop dampft → 16 Bananen fliegen, 7 in den Stiefel, der Rest begräbt Maik, Zähler „N BANANEN“, „IDEEN: 0“ → Zoom auf Maik, Schock-Augen: „ICH MEINTE IDEEN!!“ → Zoom auf Bertrand, Brille rutscht: „Hast du nicht gesagt.“ → Iris zu mit Zwinkern → Endkarte „KI liefert, was du fragst. Nicht, was du meinst.“ + Challenge ab morgen.

Musik: Mixkit „Upbeat Jazz“ ab 20,271 s.

Bauen:
```
cd anim && node render_c.js
ffmpeg -framerate 25 -i frames/f%04d.jpg -ss 20.271 -i ../../../musik/frei/upbeat-jazz.mp3 -filter_complex "[0:v]scale=1080:1920,noise=alls=8:allf=t,eq=brightness='0.015*sin(n*1.7)'[v];[1:a]atrim=0:18,asetpts=PTS-STARTPTS,afade=t=out:st=16.8:d=1.2,loudnorm=I=-14:TP=-1.5[a]" -map "[v]" -map "[a]" -c:v libx264 -pix_fmt yuv420p -crf 19 -c:a aac -b:a 192k -shortest -movflags +faststart ../R079.mp4
```
