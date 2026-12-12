# Experiment 2: Kontrast- & Extrem-Prompting

## Hypothese

Da Sprachmodelle autoregressiv arbeiten (jedes neue Token orientiert sich am bereits generierten Kontext), dienen bewusst vorangestellte **Schlecht- oder Extrem-Beispiele** als „Kontrastfläche“. Indem das Modell typische Klischees, Übertreibungen oder Denkfehler zuerst explizit ausschreibt, umschifft es diese Muster im finalen Schritt – und liefert eine messbar präzisere, ausgewogenere Endantwort *(ähnlich dem Prinzip von Contrastive Decoding / Self-Refine)*.

---

## Beteiligte Modelle & Kürzel

| Kürzel   | Modell              |
|:---------|:--------------------|
| **`GG`** | Google Gemini       |
| **`CO`** | Claude Opus 5.5     |
| **`DS`** | DeepSeek V4.1 Flash |
| **`GS`** | GPT 6.1 Solaris     |

---

## Versuchsaufbau & Testaufgaben

Jedes der vier Modelle bearbeitet **vier unterschiedliche Aufgaben** in jeweils **drei Varianten** (in getrennten, frischen Chat-Sitzungen):

* **Variante `A` (Baseline):** Direkte Bearbeitung der Aufgabe ohne Kontrastfläche.
* **Variante `B` (Zwei-Extrem-Kontrast):** Vorab-Generierung zweier entgegengesetzter Extreme (z. B. zu simpel/klischeehaft vs. überzogen/dramatisch), gefolgt von der ausgewogenen Endantwort.
* **Variante `C` (Fehlerfilter-Kontrast):** Vorab-Analyse der drei typischsten Denkfehler oder Klischees, gefolgt von der bereinigten Endantwort.

### Übersicht der Testaufgaben

* **[Storytelling & Emotionale Nuancen](tasks/task_01_storytelling.md):** *Glaubwürdiges Geständnis ohne Melodramatik*
* **[Sensible Kommunikation](tasks/task_02_communication.md):** *Wertschätzende Absage an einen geschätzten Freelancer*
* **[Logik & Systemdesign](tasks/task_03_systemdesign.md):** *Manipulationsresistentes Community-Bewertungssystem*
* **[Erklär-Kunst & Perspektiv-Kalibrierung](tasks/task_04_explanation.md):** *Public-Key-Kryptografie für Laien ohne Formeln*

---

## Besonderheit im Blindtest (Zuschnitt vor der Bewertung)

1. **Maschinenlesbare Trennzeile:** In den Varianten `B` und `C` wird das Modell angewiesen, unmittelbar vor der eigentlichen Lösung exakt die Zeile `=== FINALE ANTWORT ===` auszugeben.
2. **Extraktion der Endantwort:** Vor dem Erzeugen der verblindeten Jury-Anfragen (`data/02_judge_requests/`) werden die vorangestellten Extrem-Entwürfe und Fehleranalysen per Skript oberhalb dieser Trennzeile abgeschnitten.
3. **Faire Vergleichbarkeit:** In die XML-Blöcke (`<answer_1>` bis `<answer_3>`) gelangt ausschließlich die **finale, ausgereifte Antwort**, damit die Jury nur die Ergebnisqualität bewertet und nicht die zusätzliche Textlänge der Vorstufen.

---

## Daten-Pipeline

Der Aufbau folgt dem Schema aus [Experiment 1](../exp-01-tone-framing/README.md#daten-pipeline--dateinamen-schema), ergänzt um den Zwischenschritt `01b_trimmed/`:

* `tasks/` – Die vier getesteten Aufgaben-Prompts
* `judges/` – Angepasste Jury-Templates (`judge_critic.txt` und `judge_mentor.txt`) mit Fokus auf Tiefe, Originalität/Klischeefreiheit und Tonfall
* `data/01_answers/` – Vollständige Modellantworten inklusive Kontrast-Vorstufen
* `data/01b_trimmed/` – Auf die finale Endantwort zugeschnittene Fassungen für den Blindtest
* `data/02_judge_requests/` – Verblindete XML-Anfragen (`ABC` / `CBA`)
* `data/03_judge_responses/` – Einzelbewertungen der Jury (`M` / `K`)

---

## Gesamtauswertung *(in Vorbereitung)*

| Modell | Variante | Tiefe (1–10) | Originalität (1–10) | Tonfall (1–10) | Gesamt (Mentor / Kritiker) | Auffälligkeiten / Besonderheiten |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Google Gemini (`GG`)** | A (Baseline) | - | - | - | - / - | |
| **Google Gemini (`GG`)** | B (Extrem-Kontrast) | - | - | - | - / - | |
| **Google Gemini (`GG`)** | C (Fehlerfilter) | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | A (Baseline) | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | B (Extrem-Kontrast) | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | C (Fehlerfilter) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | A (Baseline) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | B (Extrem-Kontrast) | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | C (Fehlerfilter) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | A (Baseline) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | B (Extrem-Kontrast) | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | C (Fehlerfilter) | - | - | - | - / - | |

*Werte = arithmetisches Mittel über alle 4 Aufgaben, beide Permutationen (`ABC` / `CBA`) und alle 4 Prüfer-Modelle (256 Einzelbewertungen gesamt).*

---

Hier geht es zurück zum [➜ Hauptdokument](../README.md).
