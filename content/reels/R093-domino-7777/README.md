# R093 – 7.777 Dominosteine (22.12.2026)

Anlass: Maik fand R092 (Partikel-Text) nicht gut: immer gleiche Musik, gleiches Design, Pixel-Look, keine Kreativität, zeigt nicht, was das Modell kann.
Neu: echte 3D-Szene in Blender (`bpy` 5.3.1 per pip, Python 3.13, Cycles auf der CPU), eine Kamerafahrt, Auflösung erst am Ende (Maiks Porträt aus 6.000 Steinen, dazu 1.777 Steine Anlauf), nur Geräusche statt Musik, Petrol/Orange/Creme.

Ablauf: `kette.py 11 110` (eine Dominokette physikalisch simuliert) → `bild.py` (Porträt in Steinfarben) → `film.py <ordner> <auflösung %> <samples> <von:bis:schritt>` → `ton.py` → `txt.py` → `schnitt.sh`.
Ehrlich: simuliert ist eine Kette, übertragen mit leichtem Zeitversatz auf alle Spalten.
Tempo: 45 %, 9 Samples, 4 Prozesse parallel = ca. 7 Minuten. 75 %, 28 Samples = ca. 1 Stunde (Maik: zu lang).
Test-Variable: Look/Format = Blender-3D mit Auflösung am Ende, ohne Musik.
