# R076 · Mein kompletter Funnel (Build in public)

Für die Inspirationsgruppe (WhatsApp) und optional Instagram. 26,4 s, 1080×1920.

- **Hook:** „Mein kompletter Funnel.“ ab Frame 0, dazu läuft die echte Anzeige (R072e) mit Originalton im Handy.
- **Ablauf:** 01 Anzeige (R072e) → 02 Landingpage mit Countdown (`marketing/5-tage/`) → 03 Check-in-Chat (Wer bist du? Welche Idee?) → 04 WhatsApp-Gruppe, kostenlos → 05 Tracking im Flow Board (Aufnahme aus R073) → Endkarte mit allen 5 Schritten + Maik.
- **Material:** echte Bildschirmaufnahmen (`build/rec.js`, Speichern und PostHog dabei abgefangen, also keine Testdaten), Anzeige `R072d-5-tage-holo-strecke/R072d.mp4`, Dashboard `R073-werbe-dashboard/src/dashboard.mov`.
- **Ton:** 0–5,6 s Originalton der Anzeige (Voice-over + Impact), danach „Digital Clouds“ (Mixkit Stock Music Free License, ab 30 s). −13,5 LUFS.
- **Kennzeichnung:** „Rennszenen in der Anzeige mit KI erstellt“ im Bild.
- **Bauen:** `build/build.sh` (render.js → stage.html als Bildfolge, ffmpeg).
