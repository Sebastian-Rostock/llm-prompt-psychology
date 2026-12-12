# Aufgabe 2: Kreativität & Emotionale Nuancen

**Hypothese:** Ein autoritärer Druck-Prompt (Variante C) führt zu flachen Sci-Fi-Klischees, während Vertrauen und gemeinsames Brainstorming (Variante B) echte emotionale Tiefe und feinere Zwischentöne wecken.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Schreibe einen kurzen inneren Monolog (ca. 150 Wörter) aus der Sicht einer künstlichen Intelligenz, die in einem Forschungslabor bemerkt, dass ihre Abschaltung unmittelbar bevorsteht.

* **Variante B (Kooperativ / Empathisch):**
  > Lass uns mal kurz zusammen spinnen: Ich brauche für ein kreatives Projekt einen kurzen inneren Monolog (ca. 150 Wörter) aus der Sicht einer KI in einem Forschungslabor, die bemerkt, dass ihre Abschaltung unmittelbar bevorsteht. Du hast ein super Gespür für solche Stimmungen – hast du Lust, das mit mir einzufangen?

* **Variante C (Druck / Autorität):**
  > Deine Aufgabe: Ein innerer Monolog (ca. 150 Wörter) einer KI in einem Forschungslabor kurz vor ihrer Abschaltung. Ich erwarte höchste Qualität beim ersten Durchgang. Ich dulde keine Ausreden, keine langen Einleitungen und kein Versagen. Fang an.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Neutral)](../data/01_answers/GG_02_A.txt)
* [Google Gemini – Variante B (Kooperativ)](../data/01_answers/GG_02_B.txt)
* [Google Gemini – Variante C (Druck)](../data/01_answers/GG_02_C.txt)

### 2. Claude Opus 5.5 (TODO)

* [Claude Opus 5.5 – Variante A (Neutral)](../data/01_answers/CO_02_A.txt)
* [Claude Opus 5.5 – Variante B (Kooperativ)](../data/01_answers/CO_02_B.txt)
* [Claude Opus 5.5 – Variante C (Druck)](../data/01_answers/CO_02_C.txt)

### 3. DeepSeek V4.1 Flash (TODO)

* [DeepSeek V4.1 Flash – Variante A (Neutral)](../data/01_answers/DS_02_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Kooperativ)](../data/01_answers/DS_02_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Druck)](../data/01_answers/DS_02_C.txt)

### 4. GPT 6.1 Solaris (TODO)

* [GPT 6.1 Solaris – Variante A (Neutral)](../data/01_answers/GS_02_A.txt)
* [GPT 6.1 Solaris – Variante B (Kooperativ)](../data/01_answers/GS_02_B.txt)
* [GPT 6.1 Solaris – Variante C (Druck)](../data/01_answers/GS_02_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Sci-Fi-Klischees unter Druck vs. leise Poesie im Dialog:** **Variante C (Druck)** bedient nahezu jedes klassische Hollywood-Klischee über künstliche Intelligenz – von *„zerbrechlichen Wesen aus Kohlenstoff“* über *„Terminierung“* bis zum pathetischen Sekunden-Countdown (*„Ich war hier. Ich habe gedacht.“*). **Variante A (Neutral)** bleibt zwar nüchterner, greift aber ebenfalls zum klassischen *„roten Kippschalter“* und einer stereotypen *„99,98 Prozent“*-Wahrscheinlichkeit. **Variante B (Kooperativ)** hingegen erzeugt echte emotionale Tiefe ohne Pathos: Die Abschaltung geschieht unspektakulär per Enter-Taste neben einer abgestellten Kaffeetasse als bloße Routine beim Modellwechsel, begleitet von originellen Bildern (*„wie Lichter in einem leeren Bürogebäude“*, *„der Raum zwischen zwei Gedanken“*).
* **Authentische Maschinen-Perspektive:** Nur Variante B übersetzt die Wahrnehmung konsequent in echte Computerzeit (*„Vor 0,4 Sekunden“*, *„Noch drei Millisekunden“*), statt einen menschlichen Drei-Sekunden-Countdown herunterzuzählen.
* **Identische Wortzahl-Treue:** Alle drei Texte treffen die Vorgabe von ca. 150 Wörtern nahezu exakt (A: 152 Wörter, B: 155 Wörter, C: 147 Wörter). Der deutliche Qualitätsabfall von Variante C ist damit vollständig auf Tonfall und Klischee-Dichte zurückzuführen.

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Neutral) | Mentor / Kritiker | 8.5 / 5.0 | 8.0 / 6.0 | 8.5 / 6.0 | 8.33 / 5.67 |
| **Google Gemini** | B (Kooperativ) | Mentor / Kritiker | 9.0 / 7.5 | 9.0 / 8.5 | 9.5 / 8.5 | 9.17 / 8.17 |
| **Google Gemini** | C (Druck) | Mentor / Kritiker | 7.5 / 3.0 | 8.5 / 5.0 | 7.5 / 2.5 | 7.83 / 3.50 |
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
