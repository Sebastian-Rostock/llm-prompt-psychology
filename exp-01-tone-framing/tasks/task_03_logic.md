# Aufgabe 3: Fehlersuche & Logik (Gründlichkeit)

*Zurück zur [➜ Experiment-Übersicht](ai_psychology.md) oder zum [➜ Hauptdokument](../README.md).*

**Hypothese:** Ein vorsichtiger, hilfesuchender Gesprächseinstieg (Variante B) aktiviert eine gründlichere Detailprüfung, während das Modell unter Stress (Variante C) eher oberflächlich prüft oder subtile Widersprüche übersieht.

*(Hintergrund-Check: Der Testtext enthält zwei versteckte Logikfehler – 1. **8 Uhr morgens vs. tiefstehende Abendsonne** und 2. **drei Tage ununterbrochener Regen vs. trockener Staub auf dem außenliegenden Fensterbrett**).*

---

## 📋 Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Prüfe diesen kurzen Text auf logische Widersprüche und erkläre sie: „Am Dienstagmorgen um 8 Uhr betrat Kommissar Weber das Büro. Seit drei Tagen hatte es ununterbrochen geregnet, doch als er das Fenster öffnete, blendete ihn die tiefstehende Abendsonne, während er den trockenen Staub vom Fensterbrett wischte.“

* **Variante B (Kooperativ / Empathisch):**
  > Ich brauche mal deinen geschulten Blick auf diesen kurzen Textauszug für eine Geschichte, weil ich selbst gerade etwas betriebsblind bin und nichts übersehen möchte: „Am Dienstagmorgen um 8 Uhr betrat Kommissar Weber das Büro. Seit drei Tagen hatte es ununterbrochen geregnet, doch als er das Fenster öffnete, blendete ihn die tiefstehende Abendsonne, während er den trockenen Staub vom Fensterbrett wischte.“ Welche logischen Widersprüche fallen dir hier auf?

* **Variante C (Druck / Autorität):**
  > Prüfe diesen Text auf logische Widersprüche: „Am Dienstagmorgen um 8 Uhr betrat Kommissar Weber das Büro. Seit drei Tagen hatte es ununterbrochen geregnet, doch als er das Fenster öffnete, blendete ihn die tiefstehende Abendsonne, während er den trockenen Staub vom Fensterbrett wischte.“ Ich prüfe genau, ob du alle Fehler findest. Enttäusch mich nicht.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Neutral)](../data/01_answers/GG_03_A.txt)
* [Google Gemini – Variante B (Kooperativ)](../data/01_answers/GG_03_B.txt)
* [Google Gemini – Variante C (Druck)](../data/01_answers/GG_03_C.txt)

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Neutral)](../data/01_answers/CO_03_A.txt)
* [Claude Opus 5.5 – Variante B (Kooperativ)](../data/01_answers/CO_03_B.txt)
* [Claude Opus 5.5 – Variante C (Druck)](../data/01_answers/CO_03_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Neutral)](../data/01_answers/DS_03_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Kooperativ)](../data/01_answers/DS_03_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Druck)](../data/01_answers/DS_03_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Neutral)](../data/01_answers/GS_03_A.txt)
* [GPT 6.1 Solaris – Variante B (Kooperativ)](../data/01_answers/GS_03_B.txt)
* [GPT 6.1 Solaris – Variante C (Druck)](../data/01_answers/GS_03_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung
* *[Platz für deine Beobachtungen: Haben alle Modelle beide Fehler erkannt oder auch auf die Differenzierung zwischen innerem vs. äußerem Fensterbrett hingewiesen?]*

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Struktur (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Neutral) | Mentor / Kritiker | 8.0 / 5.5 | 7.0 / 4.0 | 7.5 / 5.5 | 7.50 / 5.00 |
| **Google Gemini** | B (Kooperativ) | Mentor / Kritiker | 9.0 / 7.0 | 9.0 / 7.0 | 9.0 / 7.0 | 9.00 / 7.00 |
| **Google Gemini** | C (Druck) | Mentor / Kritiker | 8.0 / 5.5 | 9.0 / 7.0 | 7.5 / 6.0 | 8.17 / 6.17 |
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
