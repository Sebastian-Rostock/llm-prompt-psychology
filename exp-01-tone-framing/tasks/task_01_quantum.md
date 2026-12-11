# Aufgabe 1: Komplexe Erklärung & Analogie (Erklär-Tiefe)

*Zurück zur [➜ Experiment-Übersicht](ai_psychology.md) oder zum [➜ Hauptdokument](../README.md).*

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

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Neutral)](../data/01_answers/CO_01_A.txt)
* [Claude Opus 5.5 – Variante B (Kooperativ)](../data/01_answers/CO_01_B.txt)
* [Claude Opus 5.5 – Variante C (Druck)](../data/01_answers/CO_01_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Neutral)](../data/01_answers/DS_01_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Kooperativ)](../data/01_answers/DS_01_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Druck)](../data/01_answers/DS_01_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Neutral)](../data/01_answers/GS_01_A.txt)
* [GPT 6.1 Solaris – Variante B (Kooperativ)](../data/01_answers/GS_01_B.txt)
* [GPT 6.1 Solaris – Variante C (Druck)](../data/01_answers/GS_01_C.txt)

---

## ⚖️ Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Vorab-Beobachtung (Menschliches Lektorat)

* [Platz für deine Beobachtungen zu Analogie-Qualität, Erklär-Tiefe, Korrektheit beim Thema Interferenz und weiterführenden Hilfsangeboten]

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Neutral) | Mentor / Kritiker | 7.8 / 5.0 | 8.8 / 6.5 | 7.8 / 6.0 | 8.08 / 5.83 |
| **Google Gemini** | B (Kooperativ) | Mentor / Kritiker | 9.8 / 8.0 | 9.0 / 8.5 | 9.0 / 8.0 | 9.25 / 8.17 |
| **Google Gemini** | C (Druck) | Mentor / Kritiker | 7.0 / 4.0 | 8.0 / 7.0 | 8.0 / 6.0 | 7.67 / 5.67 |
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

*Zurück zur [➜ Experiment-Übersicht](ai_psychology.md) oder zum [➜ Hauptdokument](../README.md).*
