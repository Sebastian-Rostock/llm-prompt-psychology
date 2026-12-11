# Experiment 2: Kontrast- & Extrem-Prompting

*Zurück zur [➜ Repository-Übersicht](../README.md).*

## Hypothese

Da Sprachmodelle autoregressiv arbeiten (jedes neue Token orientiert sich am bereits generierten Kontext), dienen bewusst vorangestellte **Schlecht- oder Extrem-Beispiele** als „Kontrastfläche“. Indem das Modell typische Klischees, Übertreibungen oder Denkfehler zuerst explizit ausschreibt, umschifft es diese Muster im finalen Schritt – und liefert eine messbar präzisere, ausgewogenere Endantwort *(ähnlich dem Prinzip von Contrastive Decoding / Self-Refine)*.

---

## Versuchsaufbau & Methodik

Getestet wird, ob dieselbe Kernaufgabe durch vorangestellte Kontrast-Anweisungen sichtbar gewinnt:

* **Variante `A` (Baseline):** Direkte Bearbeitung der Aufgabe ohne Kontrastfläche.
* **Variante `B` (Zwei-Extrem-Kontrast):** Vorab-Generierung einer zu simplen/klischeehaften und einer überzogenen/dramatischen Fassung, gefolgt von der ausgewogenen Endantwort.
* **Variante `C` (Fehlerfilter-Kontrast):** Vorab-Analyse der drei typischsten Denkfehler, gefolgt von der bereinigten Endantwort.

### Besonderheit im Blindtest (Zuschnitt vor der Bewertung)

* **Extraktion der Endantwort:** Vor dem Erzeugen der verblindeten Jury-Anfragen (`data/02_judge_requests/`) werden die vorangestellten Extrem-Entwürfe und Fehleranalysen per Skript abgeschnitten.
* **Faire Vergleichbarkeit:** In die XML-Blöcke (`<answer_1>` bis `<answer_3>`) gelangt ausschließlich die **finale, ausgereifte Antwort**, damit die Jury nur die Ergebnisqualität bewertet und nicht die zusätzliche Textlänge der Vorstufen.

---

## Daten-Pipeline

Der Aufbau folgt exakt dem Schema aus [Experiment 1](../exp-01-tone-framing/README.md#daten-pipeline--dateinamen-schema):

* `tasks/` – Die getesteten Aufgaben-Prompts
* `data/01_answers/` – Vollständige Modellantworten inklusive Kontrast-Vorstufen
* `data/01b_trimmed/` – Auf die finale Endantwort zugeschnittene Fassungen für den Blindtest
* `data/02_judge_requests/` – Verblindete XML-Anfragen (`ABC` / `CBA`)
* `data/03_judge_responses/` – Einzelbewertungen der Jury (`M` / `K`)

---

## Gesamtauswertung *(in Vorbereitung)*

| Modell | Variante | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt (Mentor / Kritiker) | Auffälligkeiten / Besonderheiten |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Google Gemini (`GG`)** | A / B / C | - | - | - | - / - | |
| **Claude Opus 5.5 (`CO`)** | A / B / C | - | - | - | - / - | |
| **DeepSeek V4.1 Flash (`DS`)** | A / B / C | - | - | - | - / - | |
| **GPT 6.1 Solaris (`GS`)** | A / B / C | - | - | - | - / - | |
