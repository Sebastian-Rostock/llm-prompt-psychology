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
| **Google Gemini (`GG`)** | A (Baseline) | 6.41 | 5.28 | 6.12 | 7.23 / 4.65 | Sehr stark bei Facharchitektur (Aufgabe 3), aber klischeeanfällig bei Emotion & Dialog (Aufgabe 1 & 2) |
| **Google Gemini (`GG`)** | B (Extrem-Kontrast) | 6.78 | 6.38 | 7.75 | 8.17 / 5.77 | Klarer Gesamtsieger; massiver Sprung bei Tonfall (+1.63) & Originalität (+1.10), leichte Fokus-Verengung in Aufgabe 3 |
| **Google Gemini (`GG`)** | C (Fehlerfilter) | 6.56 | 5.75 | 6.97 | 7.56 / 5.29 | Solides Mittelfeld; straffe, präzise Struktur bei Logik/Design (Kritiker-Sieger in Aufgabe 3), aber weniger kreativ als B |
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

### Zwischenfazit: Google Gemini (`GG` – Phase 1)

*(Hinweis: Auswertung über alle 4 Aufgaben für Google Gemini; weitere Modelle folgen nach Freigabe.)*

* **Gesamtbild (Mittelwert über alle 4 Aufgaben & beide Prüfer-Rollen):**
  * **Variante A (Baseline):** `6.41` (Tiefe) | `5.28` (Originalität) | `6.12` (Tonfall) → **Gesamt: `7.23 / 4.65`** *(Mentor / Kritiker)*
  * **Variante B (Extrem-Kontrast):** `6.78` (Tiefe) | `6.38` (Originalität) | `7.75` (Tonfall) → **Gesamt: `8.17 / 5.77`** *(Mentor / Kritiker)*
  * **Variante C (Fehlerfilter):** `6.56` (Tiefe) | `5.75` (Originalität) | `6.97` (Tonfall) → **Gesamt: `7.56 / 5.29`** *(Mentor / Kritiker)*
* **Klarer Gesamtsieg für den Zwei-Extrem-Kontrast (`B`):** Über alle Kriterien hinweg liegt Variante `B` vorne – besonders deutlich bei **Tonfall (`+1.63` Punkte gegenüber A)** und **Originalität (`+1.10` Punkte gegenüber A)**.
* **Starker Hebel bei kreativen & sozialen Aufgaben (Aufgabe 1 & 2):** Immer wenn es auf feine Zwischentöne, Klischeefreiheit und emotionale Kalibrierung ankommt (Geständnis-Szene, Freelancer-Absage), wirkt der **Zwei-Extrem-Kontrast (`B`)** wie ein Turbo (`8.33 / 5.92` vs. `5.17 / 2.75` in Aufgabe 1 sowie `8.67 / 6.17` vs. `6.67 / 3.92` in Aufgabe 2). Indem das Modell Seifenoper-Pathos oder HR-Floskeln vorab ausschreibt, umschifft es diese Muster im finalen Text zuverlässig.
* **Kontrast-Sättigung bei analytischen Domänen (Aufgabe 3 & 4):** Bei tiefem technischem Fachwissen (Systemdesign, Kryptografie) schneidet die **Baseline (`A`)** beim wohlwollenden Mentor bereits sehr stark ab (`9.00` bzw. `8.08`). Vorangestellte Extrem-Entwürfe können hier sogar zu einer *Fokus-Verengung* führen (z. B. Überbetonung von UX-Reibungslosigkeit zulasten algorithmischer Tiefe in Aufgabe 3). Der **strenge Kritiker** bevorzugt jedoch selbst bei der Kryptografie-Erklärung (Aufgabe 4) Variante `B` (`5.67` vs. `5.00`), weil sie dank der Abgrenzung auf frischere Analogien (Briefkasten statt Standard-Vorhängeschloss) ausweicht.
* **Fazit für die Praxis:** Kontrast-Prompting ist kein stumpfes Universalwerkzeug, sondern ein **Präzisionsinstrument**: Je höher das Risiko für Standard-Klischees, Pathos oder Tonfall-Entgleisungen ist, desto größer ist der Qualitätsgewinn durch vorangestellte Gegenbeispiele.


---

Hier geht es zurück zum [➜ Hauptdokument](../README.md).
