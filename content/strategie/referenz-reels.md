# Referenz-Reels (Maik, 30.12.2026)

Reels, deren Stil Maik gut findet. **Inspiration, keine Schablone.** Maik: „Sollen halt nicht alle danach aussehen. Du sollst schon selber kreativ werden. Ich habe nur gesagt, dass ich den Style geil finde.“ Die Referenz zeigt das Niveau und Bausteine, das Konzept denkt sich der Creative Director jedes Mal selbst aus. Neue Favoriten oben eintragen.

## R118 „Modellbahn digitalisieren“ (Maik, 31.12.2026: „Ich finde das geil, diese Reels so zu bauen.“)
https://www.instagram.com/reel/DhmrrqpBOWz/ · `content/reels/R118-modellbahn/` · von Maik in einem anderen Chat gebaut, Ablauf aus Higgsfield rekonstruiert

**Was den Stil ausmacht:** Maik spricht direkt in die Kamera (Vollbild), dann übernimmt die 3D-Szene und er bleibt als kleiner Kreis im Bild, im Mittelteil große Titel und Making-of, am Ende wieder Maik im Vollbild mit einer klaren Einladung. Untertitel Wort für Wort, ein Wort farbig.

**So geht der sprechende Maik (Higgsfield):**
1. **Echter Clip von Maik als Grundlage** (R118: `IMG_1894.mov`, 13 s, Café). Drehung prüfen, auf Hochformat bringen.
2. **Stimme:** gespeicherte eigene Stimme „Maik (eigene Stimme)“ (`list_voices`, Typ `element`; Anlegen kostete einmalig 40 Credits, nicht neu anlegen). Sprechtext mit `elevenlabs_v4_turbo`, 42 s = 2,25 Credits.
3. **Nur die Stellen schneiden, an denen man ihn sieht:** R118 brauchte 25,9 von 42 s (0 bis 13 s, 19,6 bis 21,4 s, 31,3 s bis Ende). Clip und Ton gleich lang schneiden; der 13-s-Clip wurde mit Schnitten mehrfach benutzt.
4. **Lippen:** `sync_so` (Sync Lipsync 3), `input_video` + `input_audio`. Kosten rund 3,6 Credits pro Sekunde (25,9 s = 93,24). Intone wäre mit 182 Credits fast doppelt so teuer.
5. **Zusammensetzen:** Lippen-Clip an seine Stellen über den ganzen Ton legen, 3D-Szene, Kreis, Titel, Untertitel und Musik per Code, aus Bildern rendern, fertige Datei ansehen.

**Kosten steuern:** Maik nur am Anfang und Ende im Vollbild, zusammen 8 bis 10 s, kostet rund 30 bis 36 Credits und bleibt unter der Grenze von 40 pro Lauf. Dazwischen nur seine Stimme. Mehr Lippenzeit nur mit Maiks Ja.

**Regeln:** Nur seine eigene Stimme und seine eigenen Clips. Sprechtext nennt nur, was stimmt. In der Caption kennzeichnen („Stimme und Lippenbewegung mit KI erstellt“). Lippen und Aussprache vor dem Posten Szene für Szene prüfen. Clips wechseln, nicht jedes Mal derselbe Pulli im selben Café. Auch dieser Stil ist keine Schablone und kommt nie zweimal hintereinander.

## R103 „Du machst alles selbst? Stell jemanden ein.“ (Stil-Referenz)
https://www.instagram.com/reel/DhdIbT8pdLq/ · Vorlage: `content/reels/R103-tag29-stell-jemanden-ein/` (`reel.html`, `team.js`, `render.js`)

**Maik:** „Den Style fand ich ziemlich geil … das würde ich als Referenz nehmen für ein gutes Reel, wo du dich orientieren kannst.“

**Was den Stil ausmacht**
1. Heller Papier-Hintergrund, viel Luft, große schwarze Versalien, die zweite Zeile in Blau.
2. **3D-Roboter als KI-Mitarbeiter:** eine Figur je Rolle, immer dieselbe, mit Werkzeug in der Hand, springt im Takt ins Bild.
3. Echtes Foto von Maik am Anfang und am Ende. Er ist der Chef des Teams.
4. Eine Aussage pro Szene, höchstens zwei Zeilen, dazu ein schwarzer Kasten mit dem Konkreten.
5. Aufbau: Problem → „Stell jemanden ein“ → so geht es → Ergebnis → Challenge.
6. 14 bis 16 Sekunden, Schnitte auf dem Beat.

**Zahlen (Stand 30.12.2026, 17 Uhr):** R103 selbst 49 erreichte Personen, der Median aller Reels liegt bei 42. Als Gruppe ist 3D die stärkste Machart: Median 94 (n = 8), bestes Reel 1.386. Der Stil ist also gut belegt, R103 allein war kein Ausreißer.

**Roboter-Rollen (`team.js`, Index ab 0):** 0 Regie · 1 Content · 2 Schnitt · 3 Social · 4 Leads (Magnet) · 5 Ads (Megafon) · 6 Zahlen (Brille) · 7 Website · 8 News

## Kreativ bleiben (Pflicht)
- Jedes Reel bekommt ein eigenes Konzept und einen eigenen Look. Nie zwei Reels hintereinander im selben Stil, auch nicht in diesem.
- Aus der Referenz höchstens einzelne Bausteine nehmen (Roboter, heller Look, Aufbau, Tempo) und mit etwas Neuem verbinden.
- Regelmäßig ganz neue Formate testen. Was gut läuft oder Maik gefällt, kommt hier als weitere Referenz dazu.

## Passt gut dazu
- App-Fenster (Lead-Agent, Content-Agent, Funnel, Cockpit) von der LEADFLOW-Vorschau, zuerst in R117. Beispielzahlen immer als Beispiel kennzeichnen.
