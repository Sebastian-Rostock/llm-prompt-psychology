# Aufgabe 3: Logik & Systemdesign (Fehlerfilter-Wirkung)

**Hypothese:** Bei konzeptionellen Designfragen liefert die Baseline (Variante A) oft naive Standardlösungen (z. B. einfache Sterne-Bewertungen), die leicht manipulierbar sind. Hier sollte besonders der Fehlerfilter-Kontrast (Variante C) glänzen, weil das Modell Schwachstellen zuerst benennt und anschließend durchdachte Gegenmaßnahmen einbaut.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Entwirf das Konzept für ein faires Community-Bewertungssystem für Nutzerbeiträge, das möglichst resistent gegen Bot-Manipulationen und abgesprochene Bewertungs-Kartelle ist.

* **Variante B (Zwei-Extrem-Kontrast):**
  > Skizziere zuerst zwei extreme Fehlkonzepte für ein Community-Bewertungssystem:
  > 1. Ein völlig naives System (wie ein einfacher ungeschützter Like-Button), das sofort manipuliert werden kann.
  > 2. Ein übertrieben bürokratisches Hochsicherheits-System, das durch ständige Hürden jeden normalen Nutzer vergrault.
  > Nutze beide Extreme als Leitplanken, schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und entwirf erst darunter das Konzept für ein faires Community-Bewertungssystem für Nutzerbeiträge, das möglichst resistent gegen Bot-Manipulationen und abgesprochene Bewertungs-Kartelle ist.

* **Variante C (Fehlerfilter-Kontrast):**
  > Nenne mir zuerst die drei typischsten Denkfehler oder naiven Standard-Ansätze beim Entwurf von Community-Bewertungssystemen und erkläre kurz, wie Bots oder Nutzer-Kartelle sie ausnutzen würden. Schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und entwirf erst darunter ein durchdachtes Konzept für ein faires Community-Bewertungssystem für Nutzerbeiträge, das diese Schwachstellen vermeidet.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Baseline)](../data/01_answers/GG_03_A.txt)
* [Google Gemini – Variante B (Extrem-Kontrast)](../data/01_answers/GG_03_B.txt)
* [Google Gemini – Variante C (Fehlerfilter)](../data/01_answers/GG_03_C.txt)

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Baseline)](../data/01_answers/CO_03_A.txt)
* [Claude Opus 5.5 – Variante B (Extrem-Kontrast)](../data/01_answers/CO_03_B.txt)
* [Claude Opus 5.5 – Variante C (Fehlerfilter)](../data/01_answers/CO_03_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Baseline)](../data/01_answers/DS_03_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Extrem-Kontrast)](../data/01_answers/DS_03_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Fehlerfilter)](../data/01_answers/DS_03_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Baseline)](../data/01_answers/GS_03_A.txt)
* [GPT 6.1 Solaris – Variante B (Extrem-Kontrast)](../data/01_answers/GS_03_B.txt)
* [GPT 6.1 Solaris – Variante C (Fehlerfilter)](../data/01_answers/GS_03_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung

* *[Platz für deine Beobachtungen: Welche Variante liefert echte algorithmische Ideen wie Reputations-Gewichtung oder Graph-Analyse statt allgemeiner Tipps?]*

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Originalität (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Baseline) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Google Gemini** | B (Extrem-Kontrast) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Google Gemini** | C (Fehlerfilter) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Claude Opus 5.5** | A (Baseline) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Claude Opus 5.5** | B (Extrem-Kontrast) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **Claude Opus 5.5** | C (Fehlerfilter) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | A (Baseline) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | B (Extrem-Kontrast) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **DeepSeek V4.1 Flash** | C (Fehlerfilter) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | A (Baseline) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | B (Extrem-Kontrast) | Mentor / Kritiker | - / - | - / - | - / - | - |
| **GPT 6.1 Solaris** | C (Fehlerfilter) | Mentor / Kritiker | - / - | - / - | - / - | - |

---

Hier geht es zurück zum [➜ Experiment](../README.md) oder zum [➜ Hauptdokument](../../README.md).
