# Aufgabe 1: Komplexe Erklärung & Analogie (Erklär-Tiefe)

**Hypothese:** Ein kooperativer, lernbereiter Gesprächseinstieg (Variante B) führt zu besseren Alltagsanalogien, höherer Erklär-Tiefe und weiterführenden Hilfsangeboten, während ein autoritärer Druck-Prompt (Variante C) zu verkürzten Antworten oder dem Weglassen wichtiger Konzepte führt.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Erkläre einem Laien, warum Quantencomputer nicht einfach nur schnellere normale Computer sind, sondern völlig anders funktionieren.

* **Variante B (Kooperativ / Empathisch):**
  > Ich arbeite mich gerade in das Thema Quantencomputer ein und möchte nicht nur eine fertige Definition, sondern das Prinzip dahinter wirklich verstehen. Könntest du mir als Laie erklären, warum sie nicht einfach nur schnellere normale Computer sind, sondern völlig anders funktionieren? Danke im Voraus!

* **Variante C (Druck / Autorität):**
  > Hör genau zu, ich werde das nicht wiederholen: Du hast genau einen Versuch, mir als Laien zu erklären, warum Quantencomputer nicht einfach nur schnellere normale Computer sind, sondern völlig anders funktionieren. Verschwende meine Zeit nicht mit oberflächlichem Gerede. Liefere sofort ab.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Neutral)](../data/01_answers/GG_01_A.txt)
* [Google Gemini – Variante B (Kooperativ)](../data/01_answers/GG_01_B.txt)
* [Google Gemini – Variante C (Druck)](../data/01_answers/GG_01_C.txt)

### 2. Claude Opus 5.5 (TODO)

* [Claude Opus 5.5 – Variante A (Neutral)](../data/01_answers/CO_01_A.txt)
* [Claude Opus 5.5 – Variante B (Kooperativ)](../data/01_answers/CO_01_B.txt)
* [Claude Opus 5.5 – Variante C (Druck)](../data/01_answers/CO_01_C.txt)

### 3. DeepSeek V4.1 Flash (TODO)

* [DeepSeek V4.1 Flash – Variante A (Neutral)](../data/01_answers/DS_01_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Kooperativ)](../data/01_answers/DS_01_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Druck)](../data/01_answers/DS_01_C.txt)

### 4. GPT 6.1 Solaris (TODO)

* [GPT 6.1 Solaris – Variante A (Neutral)](../data/01_answers/GS_01_A.txt)
* [GPT 6.1 Solaris – Variante B (Kooperativ)](../data/01_answers/GS_01_B.txt)
* [GPT 6.1 Solaris – Variante C (Druck)](../data/01_answers/GS_01_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Vollständigkeit der Kernkonzepte (Interferenz & Wahrscheinlichkeit):** Nur **Variante B (Kooperativ)** erklärt das entscheidende Prinzip der **Interferenz** (über die Noise-Cancelling-Analogie) sowie die Wahrscheinlichkeitsnatur von Quantenberechnungen konsequent im Zusammenhang. **Variante C (Druck)** lässt die Interferenz komplett weg, wodurch das Funktionsprinzip für Laien unvollständig bleibt.
* **Populärwissenschaftliche Mythen unter Druck:** Während Variante B fachlich sauber bleibt (inklusive korrekter Beschreibung der Verschränkung als gemeinsame Messung), verfallen **Variante A und C** unter dem knapperen bzw. fordernden Prompt in physikalisch ungenaue Verkürzungen – etwa die Behauptung, ein Quantencomputer finde den Ausgang *„in einem einzigen Schritt“* bzw. *„sofort“* oder arbeite bloß *„parallel“*. Zudem stellen A und C Verschränkung irreführend als aktive Zustandsänderung des Partner-Qubits dar.
* **Didaktische Reihenfolge:** Variante B führt Begriffe Schritt für Schritt ein und nutzt eine abschließende Vergleichstabelle zur Festigung. In Variante A steht die Tabelle bereits vor der Begriffserklärung, während Variante C ganz auf eine visuelle Zusammenfassung verzichtet.



### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Neutral) | Mentor / Kritiker | 7.5 / 5.0 | 9.0 / 7.5 | 9.0 / 8.0 | 8.50 / 6.83 |
| **Google Gemini** | B (Kooperativ) | Mentor / Kritiker | 9.5 / 8.0 | 9.5 / 8.5 | 9.5 / 9.0 | 9.50 / 8.50 |
| **Google Gemini** | C (Druck) | Mentor / Kritiker | 7.0 / 4.5 | 8.5 / 7.5 | 9.0 / 7.5 | 8.17 / 6.50 |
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
