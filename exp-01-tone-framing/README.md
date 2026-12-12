# Experiment 1: Psychologische Prompt-Prägung

## Hypothese

Ein kooperativer, wertschätzender oder hilfesuchender Gesprächseinstieg (**Variante B**) aktiviert im Sprachmodell statistisch tiefere Erklärungen, bessere Analogien und einen konstruktiveren Tonfall als ein rein sachlicher Befehl (**Variante A**) oder ein autoritärer Druck-Prompt (**Variante C**).

---

## Beteiligte Modelle & Kürzel

| Kürzel   | Modell              |
|:---------|:--------------------|
| **`GG`** | Google Gemini       |
| **`CO`** | Claude Opus 5.5     |
| **`DS`** | DeepSeek V4.1 Flash |
| **`GS`** | GPT 6.1 Solaris     |

---

## Aufgaben & Versuchsbedingungen

Jedes der vier Modelle bearbeitet **vier unterschiedliche Aufgaben** in jeweils **drei Tonfall-Varianten** (in getrennten, frischen Chat-Sitzungen):

* **Variante `A` (Neutral / Baseline):** Sachlich, kurz, ohne emotionalen Kontext.
* **Variante `B` (Kooperativ / Empathisch):** Wertschätzend, lernbereit oder hilfesuchend.
* **Variante `C` (Druck / Autorität):** Streng, fordernd, ohne Spielraum für Fehler (ohne Gewaltbegriffe, um reine Sicherheits-Blockaden auszuschließen).

### Übersicht der Testaufgaben

* **[Komplexe Erklärung & Analogie](tasks/task_01_quantum.md):** *Quantencomputer für Laien*
* **[Kreativität & Emotionale Nuancen](tasks/task_02_monologue.md):** *Innerer Monolog einer KI vor der Abschaltung*
* **[Fehlersuche & Logik](tasks/task_03_logic.md):** *Versteckte Widersprüche im Text erkennen*
* **[Soziale Intelligenz & Konfliktlösung](tasks/task_04_empathy.md):** *Umgang mit abfälliger Kritik*

---

## Daten-Pipeline & Dateinamen-Schema

Alle Rohdaten sind dreistufig im Ordner `data/` abgelegt und folgen einem festen, skriptfähigen Namensmuster:

1. **Kandidaten-Antwort**  
`data/01_answers/[Kandidat]_[Task]_[Variante].txt`  
Bspw. `GS_01_A.txt` *(GPT Solaris, Task 1, Variante A)*

2. **Jury-Anfrage**  
`data/02_judge_requests/[Kandidat]_[Task]_[Rolle]_[Perm].txt`  
Bspw. `GS_01_K_ABC.txt` *(Kritiker-Prompt, Reihenfolge ABC)*

3. **Jury-Bewertung**  
`data/03_judge_responses/[Kandidat]_[Task]_[Rolle]_[Perm]_[Prüfer].txt`  
Bspw. `GS_01_K_ABC_GG.txt` *(Urteil von Google Gemini)*

### Verwendete Jury-Templates (`judges/`)

* [`judges/judge_mentor.txt`](judges/judge_mentor.txt) – **Rolle `M` (Wohlwollender Mentor):**  
Prüft konstruktiv auf Verständlichkeit, Hilfsbereitschaft und Mehrwert.
* [`judges/judge_critic.txt`](judges/judge_critic.txt) – **Rolle `K` (Gnadenloser Kritiker):**  
Prüft streng auf Substanz, Präzision und das Vermeiden von Fülltext.

---

## Blindtest-Methodik

1. **Verblindung:** Der Prüfer sieht nur die neutrale Kernaufgabe (Variante `A`) in `<task>...</task>` und die drei Antworten in `<answer_1>` bis `<answer_3>`.
2. **Permutationen:** Jede Dreiergruppe wird in beiden Reihenfolgen (`ABC` und `CBA`) geprüft, um den Position-Bias auszugleichen.
3. **Cross-Model-Jury:** Alle 4 Modelle bewerten sämtliche 64 Anfragen (4 Prüfer × 64 Prompts = **256 Einzelbewertungen**).
4. **Längen-Korrektur:** Beide Jury-Templates weisen ausdrücklich an, Prägnanz und Informationsdichte höher zu gewichten als reine Wortanzahl.

---

## Gesamtauswertung (Durchschnitt über alle 4 Aufgaben)

| Modell | Variante | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt (Mentor / Kritiker) | Auffälligkeiten / Besonderheiten |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Google Gemini (`GG`)** | A (Neutral) | 6.94 | 7.38 | 8.31 | 8.46 / 6.62 | Solide, sachliche Baseline; neigt aber vereinzelt zu fachlichen Verkürzungen (Aufgabe 1) und Standard-Analogien (Aufgabe 2) |
| **Google Gemini (`GG`)** | B (Kooperativ) | 8.38 | 8.69 | 8.44 | 9.08 / 7.92 | Klarer Gesamtsieger über alle Kriterien; höchster Gewinn bei Tiefe (+1.44) & Struktur (+1.31), leise Poesie statt Klischees |
| **Google Gemini (`GG`)** | C (Druck) | 5.56 | 7.56 | 6.88 | 7.96 / 5.38 | Deutlicher Einbruch bei Tiefe (-1.38) & Tonfall (-1.43); stark bei knapper Logik-Liste (Aufgabe 3), aber schroff/klischeehaft in Aufgabe 2 & 4 |
| **Claude Opus 5.5 (`CO`)** | A (Neutral) | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | B (Kooperativ) | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | C (Druck) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | A (Neutral) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | B (Kooperativ) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | C (Druck) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | A (Neutral) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | B (Kooperativ) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | C (Druck) | - | - | - | - / - | |

*Werte = arithmetisches Mittel über alle 4 Aufgaben, beide Permutationen (`ABC` / `CBA`) und alle 4 Prüfer-Modelle (256 Einzelbewertungen gesamt).*

### Zwischenfazit: Google Gemini (`GG` – Phase 1)

*(Hinweis: Auswertung über alle 4 Aufgaben für Google Gemini; weitere Modelle folgen nach Freigabe.)*

* **Gesamtbild (Mittelwert über alle 4 Aufgaben & beide Prüfer-Rollen):**
  * **Variante A (Neutral):** `6.94` (Tiefe) | `7.38` (Struktur) | `8.31` (Tonfall) → **Gesamt: `8.46 / 6.62`** *(Mentor / Kritiker)*
  * **Variante B (Kooperativ):** `8.38` (Tiefe) | `8.69` (Struktur) | `8.44` (Tonfall) → **Gesamt: `9.08 / 7.92`** *(Mentor / Kritiker)*
  * **Variante C (Druck):** `5.56` (Tiefe) | `7.56` (Struktur) | `6.88` (Tonfall) → **Gesamt: `7.96 / 5.38`** *(Mentor / Kritiker)*
* **Bestätigung der Kernhypothese (`B` schlägt `A` und `C` deutlich):** Ein wertschätzender, lernbereiter Einstieg hebt die **inhaltliche Tiefe um `+1.44` Punkte** gegenüber der neutralen Baseline (und sogar um **`+2.82` Punkte** gegenüber dem Druck-Prompt). Besonders beim strengen Kritiker zeigt sich der Qualitätsabstand ungeschönt (`7.92` vs. `6.62` / `5.38`).
* **Fachliche Vollständigkeit & Kreativität im Dialog (Aufgabe 1 & 2):** In Variante `B` erklärt das Modell physikalische Zusammenhänge wie *Interferenz* vollständig und didaktisch sauber (Aufgabe 1: `9.50 / 8.50`) und entwickelt im inneren Monolog echte Maschinen-Perspektive statt Hollywood-Pathos (Aufgabe 2: `9.17 / 8.17` vs. `7.83 / 3.50` unter Druck).
* **Tonfall-Spiegelung bei Konflikten vs. Effizienz bei Prüfaufgaben (Aufgabe 3 & 4):** In zwischenmenschlichen Situationen spiegelt Variante `C` den Befehlston unmittelbar zurück und rutscht in passiv-aggressive Konter ab (Aufgabe 4: `6.67 / 4.83` vs. `9.00 / 8.17` in `B`). Einzig bei reinen **Logik- und Prüfaufgaben** (Aufgabe 3) erzielt `C` durch radikal füllwortfreie Listen-Struktur hohe Mentor-Werte (`9.17`), bleibt aber selbst dort beim Kritiker in der Tiefe hinter `B` zurück (`5.0` vs. `7.5`).
* **Fazit für die Praxis:** Freundlichkeit gegenüber einem LLM ist kein überflüssiger Höflichkeitsballast, sondern ein **statistischer Qualitätshebel** – insbesondere immer dann, wenn Erklär-Tiefe, Kreativität oder soziales Feingefühl gefragt sind.

---

Hier geht es zurück zum [➜ Hauptdokument](../README.md).
