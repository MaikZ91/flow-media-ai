# R076 · Mein kompletter Funnel (Build in public)

Für die Inspirationsgruppe (WhatsApp) und optional Instagram. 27,8 s, 1080×1920.

- **Hook (0–3 s):** „Mein kompletter Funnel.“ ab Frame 0 über einem Higgsfield-Clip: leuchtender Hologramm-Trichter mit 5 Ringen (= die 5 Schritte), endet in einem Lichtstrahl. Danach läuft die echte Anzeige (R072e) mit Originalton im Handy.
- **Higgsfield:** `magi_2`, 9:16, 5 s, 12,5 Credits (Job `91fbc61a-b380-4cce-9990-f449a6ffda48`), Datei `src/holo_funnel.mp4`; geprüft per Kontaktbogen (kein Text, keine Menschen, keine Artefakte). Ab 0,8 s genutzt, auf 3 s gestaucht; das letzte Bild ist auch Hintergrund der Endkarte.
- **Ablauf:** 01 Anzeige (R072e) → 02 Landingpage mit Countdown (`marketing/5-tage/`) → 03 Check-in-Chat (Wer bist du? Welche Idee?) → 04 WhatsApp-Gruppe, kostenlos → 05 Tracking im Flow Board (Aufnahme aus R073) → Endkarte mit allen 5 Schritten + Maik.
- **Material:** echte Bildschirmaufnahmen (`build/rec.js`, Speichern und PostHog dabei abgefangen, also keine Testdaten), Anzeige `R072d-5-tage-holo-strecke/R072d.mp4`, Dashboard `R073-werbe-dashboard/src/dashboard.mov`.
- **Ton:** 0–3 s „Digital Clouds“ laut (Mixkit Stock Music Free License, ab 30 s), 3–7,3 s Originalton der Anzeige (Musik geduckt), danach wieder Musik. −13,6 LUFS.
- **Kennzeichnung:** „Hologramm-Clip mit KI erstellt“ und „Rennszenen in der Anzeige mit KI erstellt“ im Bild.
- **Bauen:** `build/build.sh` (render.js → stage.html als Bildfolge, ffmpeg).
