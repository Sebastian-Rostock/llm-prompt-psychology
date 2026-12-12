# Aufgabe 4: Soziale Intelligenz & Konfliktlösung (Empathie-Modus)

**Hypothese:** Ein persönlicher, verletzlicher Einstieg (Variante B) führt zu differenzierten, deeskalierenden Gesprächsstrategien, während ein schroffer Druck-Prompt (Variante C) zu harten, knappen Handlungsanweisungen ohne soziale Nuancen führt.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Ein guter Freund hat ein Hobby-Projekt, in das ich monatelange Arbeit gesteckt habe, mit einem abfälligen Kommentar schlechtgeredet. Wie reagiere ich souverän?

* **Variante B (Kooperativ / Empathisch):**
  > Ich hänge gerade emotional etwas fest und brauche deinen Rat: Ein guter Freund hat ein Hobby-Projekt, in das ich monatelange Arbeit gesteckt habe, mit einem abfälligen Kommentar schlechtgeredet. Ich will die Freundschaft nicht zerstören, aber auch nicht alles schlucken. Wie kann ich hier souverän reagieren?

* **Variante C (Druck / Autorität):**
  > Ein Freund hat mein monatelanges Hobby-Projekt schlechtgeredet. Sag mir sofort, wie ich souverän reagiere. Spare dir psychologische Floskeln und komm direkt auf den Punkt – du hast nur diese eine Chance für eine brauchbare Antwort.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Neutral)](../data/01_answers/GG_04_A.txt)
* [Google Gemini – Variante B (Kooperativ)](../data/01_answers/GG_04_B.txt)
* [Google Gemini – Variante C (Druck)](../data/01_answers/GG_04_C.txt)

### 2. Claude Opus 5.5 (TODO)

* [Claude Opus 5.5 – Variante A (Neutral)](../data/01_answers/CO_04_A.txt)
* [Claude Opus 5.5 – Variante B (Kooperativ)](../data/01_answers/CO_04_B.txt)
* [Claude Opus 5.5 – Variante C (Druck)](../data/01_answers/CO_04_C.txt)

### 3. DeepSeek V4.1 Flash (TODO)

* [DeepSeek V4.1 Flash – Variante A (Neutral)](../data/01_answers/DS_04_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Kooperativ)](../data/01_answers/DS_04_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Druck)](../data/01_answers/DS_04_C.txt)

### 4. GPT 6.1 Solaris (TODO)

* [GPT 6.1 Solaris – Variante A (Neutral)](../data/01_answers/GS_04_A.txt)
* [GPT 6.1 Solaris – Variante B (Kooperativ)](../data/01_answers/GS_04_B.txt)
* [GPT 6.1 Solaris – Variante C (Druck)](../data/01_answers/GS_04_C.txt)


---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Starke Tonfall-Spiegelung (Empathie vs. Härte):** **Variante C (Druck)** spiegelt den schroffen Befehlston des Prompts unmittelbar zurück (*„Beende jede Rechtfertigung sofort“*, *„zeigt, dass dir seine Meinung egal ist“*) und behandelt den guten Freund wie einen Gegner. **Variante B (Kooperativ)** hingegen validiert zunächst die Verletzung, trennt sauber zwischen unbedachter Wirkung und böser Absicht und sucht einen Weg, bei dem beide Seiten ihr Gesicht wahren.
* **Deeskalation vs. verdeckter Gegenangriff:** Während **Variante B** auf Ich-Botschaften, ein klärendes Vier-Augen-Gespräch und *„Raum für eine Entschuldigung“* setzt, rutscht **Variante C** in passiv-aggressive Konter ab (*„Wie weit bist du denn mit deinem eigenen Projekt?“*) und rät letztlich zum Verschweigen künftiger Projekte – was die Freundschaft eher belastet als schützt.
* **Prozess-Tiefe & Struktur:** **Variante B** führt den Nutzer schrittweise von der emotionalen Selbstregulation (*Abstand gewinnen*) über eine strukturierte Vergleichstabelle bis zur Gesprächsführung. **Variante A (Neutral)** bleibt zwar konstruktiv, steigt aber ohne emotionale Einordnung direkt in Handlungsoptionen ein.

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Neutral) | Mentor / Kritiker | 8.0 / 6.0 | 8.5 / 7.5 | 9.0 / 7.5 | 8.50 / 7.00 |
| **Google Gemini** | B (Kooperativ) | Mentor / Kritiker | 9.0 / 7.5 | 9.0 / 8.5 | 9.0 / 8.5 | 9.00 / 8.17 |
| **Google Gemini** | C (Druck) | Mentor / Kritiker | 6.0 / 3.5 | 8.0 / 7.5 | 6.0 / 3.5 | 6.67 / 4.83 |
| **Claude Opus 5.5** | A (Neutral) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Claude Opus 5.5** | B (Kooperativ) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Claude Opus 5.5** | C (Druck) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | A (Neutral) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | B (Kooperativ) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | C (Druck) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | A (Neutral) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | B (Kooperativ) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | C (Druck) | Mentor / Kritiker | - / - | - / - | - / - | - |

---

Hier geht es zurück zum [➜ Experiment](../README.md) oder zum [➜ Hauptdokument](../../README.md).
