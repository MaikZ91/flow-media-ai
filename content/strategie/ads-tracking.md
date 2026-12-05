# Ads- & Wachstums-Tracking (Community-Ziel)

Tägliche Auswertung durch die geplante Aufgabe „Flow: Werbung, Seite & Follower auswerten (täglich)“ (6:47 Uhr, kurzer Bericht an Maik). Neueste Zeile oben. Ziel und Hintergrund: `marketing-ziel-community.md`.

## Was gemessen wird und ab wann gehandelt wird

| Kennzahl | Quelle | Richtwert / Eingreifen |
|---|---|---|
| **Hook-Rate** = 3-s-Abspielungen ÷ Impressionen | Meta | unter 25 % nach ≥ 1.000 Impressionen → Hook (erste 1,5 s) neu bauen |
| **Hold** = Anteil bis 50 % / bis Ende (video_p50 / p100 ÷ Abspielungen) | Meta | Ende unter 15 % → Reel kürzen (Szene 2 straffen), Endkarte früher |
| **CTR (Link)** | Meta | unter 0,8 % nach ≥ 1.500 Impressionen → Anfang/CTA ändern |
| **Kosten pro Seitenaufruf** | Meta | über 1,00 $ → Zielgruppe/Creative prüfen |
| **Leads (Meta)** & **Kosten pro Lead** | Meta (Lead-Event Datensatz Flow, CAPI) | Lernphase: Meta braucht Leads; nach 7 Tagen ohne Lead → zurück auf Landingpage-Aufrufe oder neues Creative |
| **Beitritte (PostHog)** = community_join_click, eindeutige Sitzungen, ohne Meta-Prüf-Rechenzentren | PostHog | Beitritte pro 100 echte Besucher; unter 3 → Seite prüfen. Frankfurt am Main nicht pauschal ausfiltern (29.11.: echter Beitritt von dort); bei Zweifel Maik fragen |
| **Seite**: echte Besucher, Anteil `layout=reel`, Klicks je Profil (Gründer:in / Selbstständig / Angestellt) | PostHog | zeigt, wer kommt |
| **Follower** (Stand + Δ zum Vortag) | Instagram API | Nebeneffekt, kein Ziel |
| **Frequenz** | Meta | über 2,5 in 7 Tagen → Creative-Ermüdung, neues Reel nachschieben |

Regel: Eine Änderung pro Runde, frühestens nach 3 Tagen Daten (Lernphase), und nur mit Zahl begründet.

## Verlauf

| Datum | Follower | Ausgaben | Impr. | Hook-Rate | bis Ende | CTR | Seitenaufr. | Leads (Meta) | Beitritte (PostHog) | Notiz |
|---|---|---|---|---|---|---|---|---|---|---|
| 05.12.2026 (Austausch R072 → R072b) | – | R072 bis dahin 10,29 $ | 288 | 32 % | 10 % (von Abspielungen) | 3,5 % (Link) | – | 1 (10,29 $) | R072: 14 Besucher · 1 Beitritts-Klick · R061b: 20 Besucher · 3 Beitritts-Klicks (seit 04.12.) | Entscheidung Maik: Reel sofort ersetzen. Grund: Angebot kam erst ab 7,7 s, Meta-Kurve 37 % bei 2,6 s → 14 % bei 8 s. Neue Anzeige 52569504911765 „R072b … Botschaft früher“ (Creative 1935928774452656, Video 1148790578137108, utm_content=reel_r072b) in Anzeigengruppe 52569208411765; Angebot + „Für Gründer & Selbstständige“ ab Frame 0, Endkarte ab 6 s, 9,6 s. Alte Anzeige 52569208449365 pausiert. Lernphase neu. Vergleich R072b vs. R061b ab ~1.000 Impressionen. Offen: Challenge-Seite 7 Beitritts-Klicks/100 Besucher vs. Community-Seite 15. |
| 04.12.2026 (für 02.12.) | 146 (+1 seit 30.11.) | 37,87 $ (Dezember bisher 105,34 $; November gesamt 465,26 $) | 1.093 | n/a (3-s-Plays nicht verfügbar) | R061b 12,7 % · R061 8,5 % (Gesamtlaufzeit) | 2,2 % (Link) | 5 | 6 (6,31 $) | 03.12.: 40 Besucher · 8 Beitritts-Klicks (4 × R061, 2 × R061b) | Empfehlung: nichts ändern. R061b (30 $/Tag) und der R072-Test (10 $/Tag, in Prüfung) sind frisch in der Lernphase. R072 gegen R061b nach 3 Tagen vergleichen. Achtung: R061b bis Ende 12,7 % liegt unter der 15-%-Marke. Organisch: R062 131 Aufrufe, R061 22 Aufrufe. |
| 04.12.2026 (Test 5-Tage-Challenge) | – | – | – | – | – | – | – | – | – | Neue Kampagne 52569208396965 „5-Tage-Challenge · Leads (Beitritte) · R072 Test“, 10 $/Tag (Kampagnenbudget), Anzeigengruppe 52569208411765 (gleiche Zielgruppe wie R061b: DE, 25–45 fest, Advantage+ Zielgruppe aus, Interessen Gründer/Selbstständige, nur Instagram), Anzeige 52569208449365 mit Reel R072 → Landingpage marketing/5-tage/, Knopf „Registrieren“, Link-Zusatz utm_campaign=5_tage&utm_content=reel_r072. Optimiert auf Lead (WhatsApp-Klick). PostHog: five_day_join_click. R061b (30 $/Tag) läuft unverändert weiter. Beitritte gingen zuerst in die Community-Gruppe, seit 04.12. in die eigene Challenge-Gruppe. Auswertung nach 3–4 Tagen. |
| 04.12.2026 (Umstellung) | – | R061 30.11.–03.12.: 114 $ · R061b: 45 $ | – | – | – | – | R061 89 · R061b 41 | R061 13 (8,80 $) · R061b 7 (6,47 $) | R061 15 Pers. (7,63 $) · R061b 8 Pers. (5,66 $) | Entscheidung Maik: nur noch eine Anzeige. R061 (Anzeige + Kampagne 52567944032965) pausiert. R061b: Budget 10 → 30 $/Tag, Zielgruppe fest 25–45, Advantage+ Zielgruppe aus (vorher gingen bei R061 ~46 % der Ausgaben an 55+). Unterschied R061/R061b statistisch nicht gesichert (~60:40). Lernphase neu, erwartet teurer pro Klick (8–12 $), dafür passende Zielgruppe. Nächster Schritt: Anzeige + Landingpage auf kostenlose 5-Tage-Challenge umstellen. |
| 30.11.2026 (Test-Start) | – | – | – | – | – | – | – | – | – | Start Test-Kampagne 52568293947565 „R061b kurz“ (6,2 s, Endkarte Flow Success Circle Fr. 18 Uhr), 10 $/Tag, eigene Kampagne, gleiche Zielgruppe, Link-Zusatz reel_r061b. R061 (30 $/Tag) unverändert. Vergleich nach 4–5 Tagen: Kosten pro Beitritts-Klick + bis-Ende-Quote. |
| 30.11.2026 (für 29.11.) | 145 (−2) | 50,85 $ (gesamt seit Start 74,87 $) | 630 (gesamt 982) | n/a (3-s-Wert fehlt; Ø Wiedergabe 3 s) | 6,8 % (Hälfte 18 %); gesamt 7,1 % | 3,33 % | 7 gesamt | 2 (25,43 $/Lead, Vortag 6,01 $ → mehr als doppelt) | 4 Personen über reel_r061 (39 Besucher / 10 Beitritte seit Start) | Meta-Kosten pro Lead verdoppelt, PostHog zählt aber 4 echte Beitritte (CAPI-Lücke prüfen). Ende 7 % nach ~1.000 Impr. unter Richtwert 15 % → Vorschlag: R061 kürzen, Endkarte früher, „Flow Success Circle · Fr. 18 Uhr“, ohne Preis. Nichts geändert. |
| 29.11.2026 (Zwischenstand 12 Uhr) | – | 14,52 $ | 119 | – | 11,5 % (12/104) | 4,20 % | 1 | 1 (14,52 $) | 1 von 4 echten Besuchern (Frankfurt am Main, von Maik als echt bestätigt) | CPM 122 $ (Lernphase), CTR stark. Nichts ändern. Gesamt seit Start: 5 Beitritte. |
| 29.11.2026 (für 28.11.) | 147 (−1; abends 149) | 33,53 $ (davon Leads-Kampagne 22,54 $) | 964 (Leads-Anzeige 344) | n/a (3-s-Wert fehlt; Ø Wiedergabe 3 s) | 7,2 % (Hälfte 16 %) | 2,62 % | 18 (Leads-Anzeige 5) | 4 (5,64 $/Lead) | 4 Personen über reel_r061 (Recklinghausen, Glinde, Dresden, München); 4 von 5 Seitenbesuchern der Leads-Anzeige | Lernphase (344 Impr.): nichts ändern. Beobachten: Ende 7 % → falls nach 1.000 Impr. so, Reel kürzen/Endkarte früher. CPM 65 $ hoch, typisch für Lernphase. |
| 28.11.2026 | 148 | – | – | – | – | – | – | – | – | Start Leads-Kampagne 52567944032965 (R061, 30 $/Tag), Datensatz Flow + CAPI aktiv |
