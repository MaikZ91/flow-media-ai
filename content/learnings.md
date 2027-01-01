# Learnings @flow.media.ai

Neueste Einträge oben. Format: Datum · Post · Variable/Wert · Zahlen (nach 48 h) · Schluss.

## 01.01.2027 – Hook-Vergleich über alle Anzeigen und Reels (Frage Maik)

- **Anzeigen, nach 3 Sekunden noch dabei (3-s-Plays je Einblendung):** R125 Warntafel „Nebenwirkungen“ 44 % (n = 251) · R044 „KI zieht ins All“ 39 % (750) · Wüste „Lost mit KI?“ als beworbener Beitrag 35 % (712) · Wüste mit Karte und Bertrand 34 % (567) · Sitcom Maik & Bertrand 31 % (1.127) · R067 „Keine Zeit für KI“ 30 % (1.809) · R061 „Lost mit KI?“ 28 % (3.758, 19 Leads) · R107 Café 21 % (2.296, 7 Leads, 6,99 $). Ziele und Zielgruppen der Kampagnen waren verschieden, also nur Tendenz. 44 zu 39 % ist kein sicherer Unterschied.
- **Organisch, weggewischt (`reels_skip_rate`):** am besten R093 Domino 42,7 %, „Idee und tausend KI-Tools“ 42,9 %, R094 Bauwerke 43,4 % bei 1.916 Views. Am schlechtesten „Nimm eine Nummer“ 91,5 %, „Du machst alles selbst?“ 88,9 %, Vorstellung Marketing-Team 83,1 %.
- **Muster:** Ein überraschendes Bild, das man erst verstehen will, hält besser als Listen, Ankündigungen und reine Textfragen.
- `reels_skip_rate` und `ig_reels_avg_watch_time` lassen sich je Reel über die Insights-Schnittstelle abrufen.

## 27.12.2026 – Auswertung der letzten 50 Posts (28.11.–26.12., Stand 27.12. 14:13, 184 Follower)
- **3D-Animation mit KI-Thema vorn:** R094 KI-Bauwerke 1.915 Views / 1.386 Reichweite, R093 Domino 304 / 238, R095 Labyrinth 164 / 133. Passt zu R044 „KI zieht ins All“ (650, 3D). n = 4.
- **KI-Neuigkeiten / neue Modelle:** Nano Banana 3 mit Bertrand 165, MAGI-2 152. Gegenbeispiel: zweites Bertrand-Modell-Reel nur 49.
- **Persönlich mit klarer Pointe:** Tag 17 „mein Instagram von KI posten lassen“ 154, Tag 27 (25.12.) 121, R101 Marketing-Team 79.
- **31-Tage-Challenge insgesamt schwach:** 12 Posts, Median rund 29 Views (11 bis 154).
- **Reine Werbung für die Focus-Challenge („Lost mit KI?“):** meist 21–58 Views.
- Über alle 50: 9 Likes, 1 Kommentar, 1 Speicherung, 0 Shares. Reichweite führt noch nicht zu Reaktion; nach R094 kamen nur +3 Follower am Tag.
- Vorsicht: Die 3D-Reels liefen zwischen 23 und 4 Uhr, Challenge-Posts um 15 Uhr. Uhrzeit und Format sind nicht getrennt getestet; ein Ausreißer (R094) trägt das Bild.
- Schluss (Maik, 27.12.): Hauptthema ist ab jetzt „Ich baue mein KI-Team“ (KI führen wie einen Mitarbeiter; Zeit, Geld, Unabhängigkeit). 3D ist das Mittel dafür, nicht das Thema. Siehe `content/strategie/serie-ki-team.md`.

## 11.12.2026 – P030 Karussell „1:1-Begleitung“ (10 Folien, Paper-Look)
- Link: https://www.instagram.com/p/DgzkvcJjrEs/ (gepostet 11.12.2026, 12:01)
- Variable: `format = problem-karussell-angebot` (erstes Karussell, das die 1:1-Begleitung direkt verkauft; Aufbau nach einem Mentoring-Karussell als Vorbild: Problem → Dschungel → „kein Tutorial mehr“ → eigene Geschichte → FLOW-Methode → kostenloses Erstgespräch). Maik auf Folie 1, 7 und 10, kein Preis.
- Zahlen: offen (nach 2–3 Tagen Reichweite, Saves, Sends, Klicks aufs Erstgespräch nachtragen).

## 23.11.2026 – Erste echte Zahlen über die Instagram-API (Stand 22.11. abends)
- R048 Community („Viele Ideen – aber niemand zum Austauschen?“): 87 Aufrufe, 63 Reichweite – bester Wert der Woche.
- R052 Challenge („2026 ist bald vorbei…“): 68 Aufrufe, 53 Reichweite, 1 Interaktion.
- „Hey, ich bin Maik“ (19.11.): 68 Aufrufe, 56 Reichweite. R050: 59 / 35, 2 Likes. Lokale KI (20.11.): 50 / 43.
- R053 mit Stimme (KI-Skills in Zahlen): 42 / 35 nach wenigen Stunden. R051 Workshop-Tag: 38 / 30. R049 Kundengewinnung: 21 / 18 (schwächster).
- Über alle Posts: 0 Speicherungen, 0 Shares. Reichweite kommt fast nur aus den eigenen 120 Followern.
- Schluss (vorläufig): Problem-Hook mit Mensch im Bild („niemand zum Austauschen“, „Hey, ich bin Maik“) schlägt Themen-Hooks („Kunden gewinnen mit KI“). Nächster Hebel: speicherbarer Inhalt (Liste, Anleitung, Prompt), damit Saves/Shares entstehen.

## 16.11.2026 – R044 „KI zieht ins All“ (3D-Erklär-Reel, Nachrichten-Thema)
- Variable: `thema = tech-news-3d` (erstes Reel zu einem aktuellen Tech-Thema statt eigenem Projekt, komplett 3D, kein Mensch im ersten Bild).
- Zahlen nach ca. 1 Tag (Maik, 16.11.2026): **650 Aufrufe**. Skip-Rate, Sends, Saves noch offen.
- Schluss (vorläufig): Das Format zieht, obwohl kein Mensch im ersten Bild ist. Sofort ein zweites Reel im selben Look gebaut (R045, KI-Bilanz 2022–2026), um zu prüfen, ob es am Thema oder am 3D-Look liegt.

## 18.10.2026 – Start
- Kanal neu angelegt, 0 Follower. Noch keine Daten.
- Ausgangshypothese (aus dem alten B2B-Kanal): Maik im Bild bzw. echte Bildschirmaufnahme senkt die Skip-Rate deutlich gegenüber Grafik-Einstiegen (alt: 87–95 % Grafik vs. 75–82 % Menschen).

## 01.01.2027 · R130 Glastür (Überwachungskamera-Look): bester Einstieg bisher
- Nach rund 5 Stunden: 1.131 Aufrufe, 1.064 Personen, nur 23,6 % wischen sofort weg (bisheriger Bestwert 42,7 %, R093), im Schnitt 4,8 von 12,9 s geschaut. Likes, Saves, Shares, Kommentare: 0. Kein erkennbarer Besuch der Challenge-Seite daraus.
- Gleiche Idee mit Dialog und Stimmen (R131, eine Minute früher gepostet): 3 Aufrufe, keine Aussage möglich.
- Vermutung: wirkt wie eine echte Aufnahme, ein Missgeschick ohne Worte. Offen: Büro-Szene spricht eher Angestellte an als Selbstständige.
- Nächster Test: diese Szene als Einstieg vor dem Kaffee-Reel, mit Satz für Selbstständige.
