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
| **Google Gemini** | A (Neutral) | 6.78 | 7.22 | 6.84 | 8.02 / 5.88 | |
| **Google Gemini** | B (Kooperativ) | 8.34 | 8.44 | 8.56 | 9.06 / 7.83 | |
| **Google Gemini** | C (Druck) | 5.62 | 7.50 | 5.75 | 7.46 / 5.12 | |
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

---

Hier geht es zurück zum [➜ Hauptdokument](../README.md).
