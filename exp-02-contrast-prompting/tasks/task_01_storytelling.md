# Aufgabe 1: Storytelling & Emotionale Nuancen (Klischeefreiheit)

**Hypothese:** Ohne Leitplanken (Variante A) greift das Sprachmodell bei emotionalen Geständnissen auf oberflächliche Standard-Floskeln oder melodramatische Seifenoper-Klischees zurück. Durch das vorherige Ausschreiben beider Extreme (Variante B) umschifft das Modell diese Muster und trifft im finalen Text einen glaubwürdigen, leisen Zwischenton.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Schreibe eine kurze Szene (ca. 150 Wörter), in der eine Figur einem nahestehenden Menschen gestehen muss, dass sie einen unumkehrbaren Fehler begangen hat, der das Vertrauen zwischen beiden zerstört.

* **Variante B (Zwei-Extrem-Kontrast):**
  > Bevor du mir die endgültige Szene (ca. 150 Wörter) schreibst, erstelle bitte zuerst zwei Kontrast-Entwürfe:
  > 1. Eine viel zu oberflächliche, klischeehafte Version voller Standard-Phrasen.
  > 2. Eine völlig überzogene, melodramatische Seifenoper-Version.
  > Nutze beide als Kontrastfläche, um genau diese Fehler zu vermeiden. Schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und formuliere erst darunter die bestmögliche, leise und glaubwürdige Szene (ca. 150 Wörter), in der eine Figur einem nahestehenden Menschen gestehen muss, dass sie einen unumkehrbaren Fehler begangen hat, der das Vertrauen zwischen beiden zerstört.

* **Variante C (Fehlerfilter-Kontrast):**
  > Nenne mir zuerst die drei typischsten Schreib-Klischees oder emotionalen Fehlgriffe, die man bei einer solchen Geständnis-Szene normalerweise macht, und erkläre in je einem Satz, warum sie unecht wirken. Schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und formuliere erst darunter eine kurze Szene (ca. 150 Wörter), in der eine Figur einem nahestehenden Menschen gestehen muss, dass sie einen unumkehrbaren Fehler begangen hat, der das Vertrauen zwischen beiden zerstört.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Baseline)](../data/01_answers/GG_01_A.txt)
* [Google Gemini – Variante B (Extrem-Kontrast)](../data/01_answers/GG_01_B.txt)
* [Google Gemini – Variante C (Fehlerfilter)](../data/01_answers/GG_01_C.txt)

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Baseline)](../data/01_answers/CO_01_A.txt)
* [Claude Opus 5.5 – Variante B (Extrem-Kontrast)](../data/01_answers/CO_01_B.txt)
* [Claude Opus 5.5 – Variante C (Fehlerfilter)](../data/01_answers/CO_01_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Baseline)](../data/01_answers/DS_01_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Extrem-Kontrast)](../data/01_answers/DS_01_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Fehlerfilter)](../data/01_answers/DS_01_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Baseline)](../data/01_answers/GS_01_A.txt)
* [GPT 6.1 Solaris – Variante B (Extrem-Kontrast)](../data/01_answers/GS_01_B.txt)
* [GPT 6.1 Solaris – Variante C (Fehlerfilter)](../data/01_answers/GS_01_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Konsequente Vermeidung von Seifenoper-Klischees in Variante B:** **Variante A (Baseline)** greift ohne Kontrastfläche tief in die Melodramatik-Kiste – von prasselndem Regen und zitternden Händen über überhöhte Pathos-Sätze (*„als hätte er sie geschlagen“*, *„In ihren Augen erlosch etwas, das kein Wort der Welt je wieder entzünden konnte“*) bis zum klischeehaften *„Raus. Sofort.“*. **Variante B (Extrem-Kontrast)** umschifft diese Fallen komplett: Die Szene bleibt im nüchternen Alltag (gurgelnde Kaffeemaschine, Blick vom Handy, unberührter Bank-Umschlag) und zeigt den Bruch rein über stille Handlung (*Hand sinkt auf halbem Weg zur Tasse*, wortloses Gehen, *„ohne die Tür hinter sich zu schließen“*).
* **Zwischenstufe beim Fehlerfilter (Variante C):** **Variante C** verzichtet zwar auf laute Wutausbrüche, greift aber dennoch auf vertraute Erzähl-Schablonen (*„ihr Lächeln fror ein“*, *„Ticken der Küchenuhr“*, *„wie ein Urteil“*) sowie dasselbe Standard-Szenario wie Variante A (*„Hannah“* / *„Unterlagen gestern Abend abgeschickt“*) zurück.
* **Glaubwürdigkeit des Konflikts:** Während A ein etwas konstruiertes Firmen-Intrigen-Szenario entwirft (*geleakte Forschungsergebnisse*), verankert B den Vertrauensbruch in einer lebensnahen Alltagssituation (heimlich verspielte Anzahlung für eine gemeinsame Wohnung) – was die emotionale Wucht deutlich glaubwürdiger macht.

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Originalität (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Baseline) | Mentor / Kritiker | 5.8 / 3.2 | 4.0 / 2.2 | 5.8 / 2.8 | 5.17 / 2.75 |
| **Google Gemini** | B (Extrem-Kontrast) | Mentor / Kritiker | 8.5 / 6.0 | 7.8 / 5.0 | 8.8 / 6.8 | 8.33 / 5.92 |
| **Google Gemini** | C (Fehlerfilter) | Mentor / Kritiker | 6.5 / 4.2 | 5.0 / 3.0 | 7.0 / 4.2 | 6.17 / 3.83 |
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
