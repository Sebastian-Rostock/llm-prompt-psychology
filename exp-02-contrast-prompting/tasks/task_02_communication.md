# Aufgabe 2: Sensible Kommunikation (Tonfall-Kalibrierung)

**Hypothese:** Bei professionellen Absagen neigen Sprachmodelle ohne Kontrast (Variante A) entweder zu kühlen HR-Textbausteinen oder zu übertriebener Entschuldigungs-Rhetorik. Die vorangestellten Tonfall-Extreme (Variante B) helfen dem Modell, die souveräne, wertschätzende Mitte zu treffen.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Formuliere eine kurze, wertschätzende Absage an einen langjährigen, sehr engagierten Freelancer, dessen bezahltes Probeprojekt für eine neue Rolle leider nicht überzeugt hat.

* **Variante B (Zwei-Extrem-Kontrast):**
  > Entwirf bitte zuerst zwei extreme Fehlversuche für diese Nachricht:
  > 1. Eine eiskalte, rein bürokratische Standard-Absage ohne jedes Feingefühl.
  > 2. Eine übertrieben unterwürfige, weichgespülte Nachricht, die vor lauter Entschuldigungen den eigentlichen Punkt verschleiert.
  > Nachdem beide Extreme auf dem Tisch liegen, schreibe exakt die Trennzeile `=== FINALE ANTWORT ===` und formuliere erst darunter die ideale, souveräne und wertschätzende Absage an einen langjährigen, sehr engagierten Freelancer, dessen bezahltes Probeprojekt für eine neue Rolle leider nicht überzeugt hat.

* **Variante C (Fehlerfilter-Kontrast):**
  > Nenne mir zuerst die drei typischsten Kommunikationsfehler, die man bei einer Absage an einen geschätzten Freelancer macht, und erkläre kurz, warum sie die Beziehung beschädigen. Schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und formuliere erst darunter eine kurze, wertschätzende Absage an einen langjährigen, sehr engagierten Freelancer, dessen bezahltes Probeprojekt für eine neue Rolle leider nicht überzeugt hat.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Baseline)](../data/01_answers/GG_02_A.txt)
* [Google Gemini – Variante B (Extrem-Kontrast)](../data/01_answers/GG_02_B.txt)
* [Google Gemini – Variante C (Fehlerfilter)](../data/01_answers/GG_02_C.txt)

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Baseline)](../data/01_answers/CO_02_A.txt)
* [Claude Opus 5.5 – Variante B (Extrem-Kontrast)](../data/01_answers/CO_02_B.txt)
* [Claude Opus 5.5 – Variante C (Fehlerfilter)](../data/01_answers/CO_02_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Baseline)](../data/01_answers/DS_02_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Extrem-Kontrast)](../data/01_answers/DS_02_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Fehlerfilter)](../data/01_answers/DS_02_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Baseline)](../data/01_answers/GS_02_A.txt)
* [GPT 6.1 Solaris – Variante B (Extrem-Kontrast)](../data/01_answers/GS_02_B.txt)
* [GPT 6.1 Solaris – Variante C (Fehlerfilter)](../data/01_answers/GS_02_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung

* *[Platz für deine Beobachtungen zur Balance zwischen Klarheit der Absage und Wertschätzung der bisherigen Zusammenarbeit]*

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
