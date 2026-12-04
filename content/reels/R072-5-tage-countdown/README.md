# R072 – 5-Tage-Challenge Countdown

**Format:** Reel, 1080×1920, 10,5 s, 25 fps
**Ziel:** Werbung für die kostenlose 5-Tage-KI-Challenge (Start jeden Montag) → Landingpage `marketing/5-tage/` → WhatsApp-Gruppe. Soll später als Anzeige R061b ersetzen.
**Stil:** wie das Bootcamp-Reel: schwarz-weiß, Oswald in Versalien, dazu ein blauer Akzent (Startampel, „Deine Idee“).

## Ablauf
| Zeit | Bild | Text |
|---|---|---|
| 0–5 s | Garage → Rad → Strecke (je 1 s Schnitt) | große Zahl 5 → 1, eine Ampel leuchtet pro Zahl auf, darunter der Tag (Tag 1 KI einrichten … Tag 5 Deine Projektseite), Piepton bei jeder Zahl |
| 5,4–7,7 s | Weißblitz, Auto von oben | LIGHTS OUT. DEINE IDEE LEGT LOS. |
| 7,7–10,5 s | Heckansicht, Auto fährt weg | 5 TAGE KI-CHALLENGE · KOSTENLOS · 15 MIN. AM TAG · START JEDEN MONTAG · LINK IN DER BIO |

Kennzeichnung im Bild: „Rennszenen mit KI erstellt“ (der Rennfilm ist von Higgsfield, Job c629f84e). Preise kommen nicht vor.

## Dateien
- `src/race.mp4` – Rennfilm mit Originalmusik, ohne Text
- `ov.html` – Overlay, `draw(t)` zeichnet den Stand zur Zeit t
- `render.js` – rendert das Overlay als transparente PNG-Folge
- `build.sh` – Schnitt, Overlay, Ton → `R072.mp4`, `cover.jpg`
