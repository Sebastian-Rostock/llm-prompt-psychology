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

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Souveräne Mitte ohne Schablonen-Charakter in Variante B:** **Variante A (Baseline)** verfällt in typisches KI-Schablonen-Verhalten und gibt denselben Text samt Metatext-Einleitung doppelt aus (Du- und Sie-Form), was wie ein unpersönlicher HR-Textbaustein wirkt. **Variante B (Extrem-Kontrast)** verzichtet auf jede Einleitung, wählt für den langjährigen Partner selbstverständlich die persönliche Du-Ansprache und trifft eine ruhige, erwachsene Balance zwischen unmissverständlicher Absage und ehrlicher Wertschätzung (*„In deinem angestammten Bereich bist du für uns nach wie vor eine feste und extrem wichtige Größe“*).
* **Saubere Trennung von Qualität und Rollen-Passung:** Nur **Variante B** hebt hervor, dass die gewohnte Arbeitsqualität stimmt und lediglich ein *anderer Schwerpunkt* gesucht wird – so bleibt das Gesicht des Freelancers gewahrt, ohne die Entscheidung weichzuspülen. **Variante C (Fehlerfilter)** formuliert die Absage dagegen deutlich holpriger (*„So sehr wir ... schätzen, müssen wir dir ... leider absagen“*).
* **Organisatorische Vollständigkeit & Dramaturgie:** Während **Variante C** die Vergütung des bezahlten Probeprojekts komplett vergisst und **Variante A** die Rechnungsstellung bereits im zweiten Satz anspricht, platziert **Variante B** den Hinweis auf die Rechnung souverän am Ende beim Gesprächsangebot.

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Originalität (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Baseline) | Mentor / Kritiker | 7.0 / 4.0 | 5.8 / 3.2 | 7.2 / 4.5 | 6.67 / 3.92 |
| **Google Gemini** | B (Extrem-Kontrast) | Mentor / Kritiker | 8.8 / 6.2 | 8.2 / 5.2 | 9.0 / 7.0 | 8.67 / 6.17 |
| **Google Gemini** | C (Fehlerfilter) | Mentor / Kritiker | 7.5 / 5.2 | 7.2 / 4.2 | 8.5 / 5.2 | 7.75 / 4.92 |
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
