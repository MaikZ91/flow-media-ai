# R094 – Wenn KI ein Bauwerk wäre (23.12.2026)

Maiks Idee: höchste Bauwerke als 3D-Animation, Größe = Stärke der KI-Modelle seit ChatGPT.
Maßstab: Epoch Capabilities Index (epoch.ai/data/eci_scores.csv, Stand 23.12.2026), linear umgerechnet: GPT-3.5 (105,29) = 157 m, GPT-Ada (177,39) = 1.008 m.
| Modell | ECI | umgerechnet | Bauwerk |
|---|---|---|---|
| GPT-3.5 Turbo (Juni 2023, steht für ChatGPT 2022) | 105,3 | 157 (gesetzt) | Kölner Dom 157 m |
| GPT-4 (Juni 2023) | 119,9 | 329 | Eiffelturm 330 m |
| GPT-4o mini | 123,4 | 371 | Fernsehturm Berlin 368 m |
| GPT-4o | 128,6 | 432 | Empire State Building 443 m (mit Antenne) |
| Gemini 2.5 Pro (Juni 2025) | 144,8 | 623 | Shanghai Tower 632 m |
| GPT-5 | 150,0 | 685 | Merdeka 118 679 m |
| GPT-5.6 Sol | 162,9 | 837 | Burj Khalifa 830 m |
| GPT-Ada | 177,4 | 1.008 (gesetzt) | Jeddah Tower, geplant mind. 1.008 m, Dezember 2026 gut 500 m hoch |

Modelle sind passend zu den Bauwerken ausgewählt. Opus 5.6 hat noch keinen ECI-Wert. ECI ist eine willkürliche Skala: Bild zum Verstehen, keine Messung.
Technik: `film.py` (Szene, Kamera) + `bau.py` (alle Bauwerke als Code), Blender Cycles 45 %, 8 Samples, 24 fps, 4 Prozesse parallel; `text.py`, `ton.py`, `schnitt.sh`.
Musik: „Dark Shadows“, Ahjay Stelino (Mixkit, Free License, ID 64), Einsatz bei 25,2 s auf das Wachsen des Jeddah Tower gelegt; Geräusche selbst erzeugt.
