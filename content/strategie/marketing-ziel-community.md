# Oberstes Marketing-Ziel: Reel → Community-Seite → WhatsApp-Community

Festgelegt von Maik am 28.11.2026. Gilt, bis Maik es ändert.

> **Änderung 05.12.2026 (Maik):** Der Funnel ist jetzt die **5-Tage-KI-Challenge** (Reel → https://maikz91.github.io/flow-media-ai/marketing/5-tage/ → WhatsApp-Challenge-Gruppe), nicht mehr die Community. „In der Community merke ich: Was soll ich da machen? Man muss sich für einen Zweck treffen.“ In der Challenge sehen die Leute sofort, wie Maik arbeitet, und bekommen gleich Aufgaben. Messgröße: `five_day_join_click` (echte Besucher). Budget ab 05.12.: Challenge-Kampagne 52569208396965 30 $/Tag, Community-Kampagne 52568293947565 10 $/Tag. Der Rest dieser Datei beschreibt den Stand bis dahin.

## Das Ziel

Ein beworbenes Reel finden, das genau die Zielgruppe anspricht (Gründer und Selbstständige, siehe CLAUDE.md Abschnitt 3), ihr Problem trifft und Maiks Positionierung zeigt. Wer es sieht, geht auf die Community-Seite (https://maikz91.github.io/flow-media-ai/marketing/community/) und von dort in die WhatsApp-Community.

**Messgröße:** echte Beitritte, also Join-Klicks auf der Community-Seite (PostHog-Event `community_join_click`, ohne Bots). Follower, Views und Seitenaufrufe sind nur Zwischenwerte.

Das Problem wird Schritt für Schritt gelöst: Reel testen → messen → das Bessere behalten → nächste Variante.

## Die zwei Wege (Stand 28.11.2026)

| Weg | Rolle | Warum |
|---|---|---|
| **Reel → Community-Seite → WhatsApp** | **Hauptweg, hier liegt der Fokus** | bringt die richtigen Leute direkt in die Community, ohne Handarbeit |
| Follower-Anzeige → Follower per DM in die Community einladen | Übergang, zweitrangig | mehr Follower geben Vertrauen auf dem Profil (144 → Richtung 1000), bringen aber noch keine Kunden. Maiks Eindruck: oft die falschen Leute (z. B. Profile mit 16 Followern, keine Gründer) |

DMs schreibt Maik selbst, nichts wird automatisch versendet.

## Was bisher bekannt ist

- **Hook:** Das Original R058 („Mitten in der Wüste …“) hat organisch die niedrigste Überspringrate aller Reels (44,7 % bei 893 Reichweite). Die anderen Reels liegen meist bei 65–78 %.
- **Tipp-Aufbau hält länger:** R058-v2 mit Tipp „Fang mit einer Aufgabe an“ hielt in der Anzeige mehr Leute bis 25 % (39 % statt 34 %) und brachte 14 Follower für je 1,44 $.
- **Community-Reel ohne Tipp → Landingpage:** etwa 29 echte Besucher, 0 Beitritte. Danach kam die Stammtisch-Box auf die Seite.
- **Die ersten echten Beitritte** kamen über die Bild-Anzeige B (2 Personen).
- Link-Klick-Anzeigen ziehen viele Klicker mit wenig Interesse an. Darum ist die Landingpage-Kampagne auf Seitenaufrufe optimiert.

## Laufender Test

- Ab 28.11.2026: „Community-Reel mit Tipp · Landingpage“ (`utm_content=reel_tipp`) ersetzt das Community-Reel ohne Tipp (`reel_landingpage`), 30 $/Tag.
- Auswertung nach 2–3 Tagen: Kosten pro Seitenaufruf, Beitritte pro 100 Besucher, wer genau beitritt.

## Stand 28.11.2026 (Abend)

- Follower-Anzeigen sind aus. Es läuft **nur noch eine Anzeige**: R061 (Drehbuch Nr. 2, Variante B mit KI-Hologramm, Stimme Orion) → Community-Seite, `utm_content=reel_r061`, 30 $/Tag (Ad 52567934180765).
- Community-Seite im Look des Reels umgebaut (Wüste/KI-Hologramm-Szene als Hintergrund bzw. Reel rechts, „Gründer & Selbstständige · LOST MIT KI?“, PostHog `layout=reel`).
- R061 organisch gepostet: https://www.instagram.com/reel/DgSLONHg5CM/

## Meta-Messung (Stand 28.11.2026)

- Pixel/Datensatz im Business-Portfolio „Flow Media AI“: **„Flow“, ID 1012935401238191** (der alte Pixel 1135098089124774 hängt nur am Werbekonto und wird nicht mehr genutzt).
- Beitritte über eine Anzeige (fbclid im Link) meldet die Supabase-Funktion `flow-meta-capi` server-seitig als **Lead** (ohne Cookie; Datenschutz Abschnitt 6b). Token: Systemnutzer „Flow“, Supabase-Secret. Test am 28.11.: events_received 1.
- Mit Pixel-Einwilligung (Fußzeile „Ja“) meldet stattdessen der Browser-Pixel.
- Datensatz „Flow“ ist seit 28.11. mit dem Werbekonto 518708974888646 verbunden. Seit 28.11. läuft die neue Kampagne „Community · Leads (Beitritte) · R061“ (52567944032965, Ziel Leads, Optimierung auf das Lead-Event des Datensatzes Flow, 30 $/Tag, gleiche Zielgruppe und gleiches R061-Reel); die alte Landingpage-Aufrufe-Kampagne (52567837237365) ist pausiert. Anfangs wenige Leads → Meta lernt langsam; nach 5–7 Tagen auswerten.

Tägliches Tracking (Follower, Seite, Anzeige, Richtwerte fürs Eingreifen): `ads-tracking.md`.

**Seit 29.11.2026:** Der KI-Stammtisch heißt jetzt **Flow Success Circle** (Erfolgszirkel, freitags 18–19 Uhr, hybrid Bielefeld/Münster/online; Projekte teilen, Ziel für die Woche, Accountability). Achtung: R061-Video und Anzeigentext nennen noch „KI-Stammtisch Fr. 19 Uhr“.

## Nächste Schritte

Drehbuch mit vier Varianten (5–7 s) und Testplan: `drehbuch-2-community-reel.md`.

1. Tipp-Version auswerten.
2. Neues Reel nach dem stärksten Muster bauen: Hook wie im Original R058 (starkes Bild + Frage, bei der die Zielgruppe nickt), dann ein echtes Problem aus den fünf Säulen (`problem-zu-loesung.md`) und als Lösung die Community, mit klarem Grund zum Beitreten (kostenlos, Stammtisch, Austausch mit Gründern).
3. Pro Runde immer nur eine Sache ändern (Hook, Mitte oder Schluss), damit klar ist, was wirkt.
4. Prüfen, ob die Community-Seite selbst bremst: Besucher ohne Beitritt, Scrolltiefe, Klicks auf den Button.

## Begrüßungs-Chat vor dem Beitritt (04.12.2026)

Auslöser: ein unpassender Beitritt aus der Anzeige; seit 30.11. klickten 16 von 34 auf „Angestellt“. Seitdem öffnet jeder Rollen-Knopf auf der Community-Seite einen Chat im Flow-Look: Maik begrüßt (fester Text, kein KI-Bot), stellt eine Frage („Wer bist du, was reizt dich an KI, welches Projekt?“), Freitext Pflicht (mind. 15 Zeichen). Die Antwort landet in Supabase `flow_community_intro` (nur Einfügen öffentlich, Status neu/gesehen/drin/abgelehnt), erst danach kommt der WhatsApp-Knopf. Der Beitritt wird erst bei diesem Knopf an Meta gemeldet (Lead), also nur für Leute, die sich vorgestellt haben. PostHog: `community_intro_open`, `community_intro_sent`, `community_join_click` (cta „chat“). Datenschutz 6c. Vergleichen: Beitritte pro Tag und Kosten pro Lead vor/nach dem 04.12.

**Update 04.12.2026 (Abend):** Am Ende des Chats teasert Maik die 5-Tage-Challenge: zwei Knöpfe „Zur 5-Tage-Challenge →“ (Gruppe aus `marketing/5-tage/config.js`) und „In die Community →“, dazu der Link „Erst mal ansehen“. Der dritte Knopf heißt „KI-interessiert“ statt „Angestellt“ (Rolle `ki_interessiert`). **An Meta wird nur noch ein Beitritt von Gründer:innen und Selbstständigen gemeldet** (CAPI und Pixel, `data-lead="nein"` bei KI-interessiert), damit die Werbung auf diese Zielgruppe optimiert. PostHog `community_join_click` hat jetzt `ziel` (challenge/community).

## Offene Idee: zwei Wege durch die Challenge (14.12.2026, Maik: „im Hinterkopf behalten, jetzt nichts ändern“)

- **Befund 14.12.:** Erster Kohorten-Tag, niemand hat Tag 1 abgeschlossen, Umfrage seit Start 0. Beitritts-Klicks Dezember mit Rolle: 15 KI-interessiert, 4 Gründung, 3 selbstständig. Drei Rückmeldungen auf Maiks Nachfrage: zu stressiger Arbeitsalltag; Sorge, es im Job nicht einsetzen zu können und wieder zu verlernen; passt weder in der Umsetzung noch zeitlich (Supabase `flow_umfrage`, umfrage `focus-challenge-2026-12-abbruch`).
- **Hürden in Tag 1 (aktuell):** bezahltes Abo nötig, obwohl als kostenlos beworben; Desktop-App + Projektordner, obwohl alle per Handy kommen; ca. 10 Bildschirme vor der ersten eigenen Aktion; Umfrage-Chat vor Tag 1 wird erst am Ende gespeichert.
- **Testseite (nicht verlinkt):** `marketing/5-tage/tag1-handy.html` – Tag 1 in 5 Minuten am Handy, kostenlos, Claude/ChatGPT öffnen oder laden (Play Store/App Store), Projektkarte, Screenshot in die Gruppe. PostHog-Events `t1h_*`.
- **Idee, wenn Maik es angehen will:** Rollenwahl am Start entscheidet den Weg. „Bei der Arbeit“ (Angestellte): eine echte Arbeitsaufgabe in 5 Min. (E-Mail, Protokoll, Text), danach passt das Komplettpaket. „Mein Business“ (Selbstständige/Gründer): Projektkarte oder Business-Aufgabe, danach Erstgespräch/1:1. Anzeigen bleiben, wie sie sind; nach Rolle messen, wer startet, durchhält, kauft.
- Weitere Optionen (nicht beschlossen): Zielgruppe im ersten Satz der Anzeigen, Interessen „Unternehmen“/„KMU“ entfernen, Rolle „KI-interessiert“ auf der Seite nach hinten.

## Challenge-Seite seit 23.12.2026: „Bau dir …“ für alle (Maik: „Stell auf 100 Prozent“)

- Alle Besucher von `marketing/5-tage/` sehen dieselbe Seite, sie liegt direkt in `index.html` (keine Umleitung mehr; `idee.html` leitet nur weiter, die frühere Fassung liegt in `neu.html`; PostHog `variante`/`ab` = `idee`). Der A/B-Test Vertrauensseite gegen Story-Seite (seit 21.12.) ist damit beendet; beide bleiben über `?ab=vertrauen` und `?ab=story` ansehbar.
- Aufbau: Handys mit Business-Anwendungen (Website, Business-Cockpit, Anfragen-Agent, Angebote, Content, Buchung, Kunden-App, eigene Idee) laufen von selbst durch, dann Chat, dann WhatsApp-Gruppe. Events: `five_day_regal_view` (`auto` = von selbst), `five_day_chat_open`, `five_day_chat_role`, `five_day_join_click`.
- Look-Vorgabe von Maik: heller Papier-Look, große schwarze Versalien, eine blaue Zeile, echte Handys. Kein dunkler Blau-Glow, keine 3D-Deko, keine Hunde, keine Spielerei: Anwendungen für Selbstständige und Gründer.
- Vergleich nur noch vorher/nachher (nicht zeitgleich), deshalb vorsichtig auswerten.
- **25.12.2026 abends – erste bestätigte Beitritte auf der neuen Seite:** Drei Klicks zur WhatsApp-Gruppe (13:33 über R088, 18:33 und 18:43 über R097), alle drei laut Maik wirklich in der Gruppe. Angaben: 1× KI-interessiert, 2× selbstständig. Seit `bauen-knopf-sofort` etwa 6 Besucher, 3 Beitritte; alle drei öffneten den Chat zuerst über „Kostenlos mitmachen“, nicht über den neuen Knopf. Sehr kleine Zahlen, Auswertung am 27.12. Offen: Machen sie Tag 1?
- **25.12.2026 mittags – Knopf sofort (Maik: „Zeig den Knopf direkt ab Sekunde 1“):** „Möchte ich bauen“ steht jetzt bei jedem Beispiel innerhalb der ersten Sekunde, auch bei den zwei Agenten (vorher erst nach gut 6 s). PostHog: `variante=bauen-knopf-sofort`.
- **25.12.2026 – Knopf „Möchte ich bauen“ an jedem Beispiel (Maik):** Auf der Challenge-Seite `marketing/5-tage/` erscheint nach jedem Beispiel direkt unter dem Preisband ein blauer Knopf und öffnet den Chat passend zum Beispiel. Bei den zwei Agenten kommt er, sobald das Ergebnis zu sehen ist. Beispiele stehen länger (Agenten 8,8 s, übrige rund 3 s). Grund: Von ~14 Anzeigen-Besuchern sahen 5 fast alle Beispiele, aber nur 1 öffnete den Chat. PostHog: `variante=bauen-knopf`, `five_day_chat_open.cta` = `beispiel` (neuer Knopf) oder `idee` (Knopf unten). Zahlen ab hier neu zählen.
- **24.12.2026, Gesicht über dem Knopf (Maik: „Ja mach“):** Befund aus 20 Anzeigen-Besuchen seit 23.12. nachmittags: 13 sahen mindestens 7 der 8 Beispiele, 3 scrollten (alle drei tippten auf „Impressum“), 0 tippten auf den Knopf. Darum steht über dem Knopf jetzt Maiks Bild mit Sprechblase (wer, was, wo es losgeht) statt „Keine AI-Skills nötig“. Impressum mit Bild, einem Satz und „Zurück zur Challenge“ (nur bei Besuch von der Challenge). Auswertung ab hier neu: PostHog `five_day_landing_view.variante = idee-maik`.
- **24.12.2026, Agenten zuerst (Maik):** Reihenfolge der Beispiele auf der Challenge-Seite jetzt Lead-Agent, Content-Agent mit Creative Director, Kunden-App, Website, danach Cockpit, Anfragen, Angebote, Buchung, eigene Idee. Die beiden Agenten laufen als Szene von rund 7 Sekunden: Problem → Agent arbeitet → Ergebnis („Du prüfst und schickst ab“, kein automatischer Versand). Das alte Content-System ist im Content-Agenten aufgegangen. Auswertung ab hier neu: PostHog `five_day_landing_view.variante = agenten` (nur wenige Stunden) bzw. ab dem Team-Teil `agenten-team`; `panel_index` ist nicht mit früher vergleichbar, `panel_name` nutzen.
- **24.12.2026, Team und Über mich (Maik):** Neuer Teil „Bau dir dein eigenes Team“ direkt unter den Beispielen (Flow-DNA-Skills = spezialisierte, selbst entwickelte Skills, deshalb so schnell; Früher → Mit Flow DNA; spart Zeit und Kosten), dazu ein ausführliches „Hi, ich bin Maik“ mit dem Weg F · L · O · W am Ende. Skills nur allgemein nennen; **offen: Maik legt fest, welche Skills in die Challenge kommen, dann in die Tage einbauen.** Messung: `five_day_team_view`, `five_day_ueber_view`.
- **24.12.2026, Vorher/Nachher (Maik):** Band an jedem Beispiel: Content-Agentur ab 750 €/Monat (blckalpaca.at, deutsche Einsteiger-Pakete), Lead-Agentur ab 1.500 €/Monat (searchlab.nl), App-Prototyp ab 5.000 € (business-on.de), Website ab 1.000 € (experte.de, Freelancer) gegen Agent bzw. 5 Tage je 15 Minuten. Immer der untere Einstiegspreis, Quellen unter den Beispielen. Keine Stunden-Ersparnis behaupten, solange Maik keine eigene gemessen hat. Über-mich-Bild: echtes Brückenfoto, **kein KI-Bild von Maik auf dieser Seite**. Auswertung: `variante = agenten-preise`.
- Tempo-Regel von Maik (23.12.): Besucher kommen aus Instagram und haben keine Zeit. Angebot in der ersten Sekunde klar (Überschrift „In 5 Tagen baust du …“, „Kostenlose Challenge“), rund 1,5 s pro Idee, Animationen höchstens 2 s.
