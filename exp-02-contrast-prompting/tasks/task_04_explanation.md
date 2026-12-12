# Aufgabe 4: Erklär-Kunst & Perspektiv-Kalibrierung

**Hypothese:** Bei technischen Themen für Laien schwanken Modelle ohne Kontrast (Variante A) oft zwischen unverständlichem Fachjargon und ungenauen „Zauberkasten“-Analogien. Durch das Abstecken beider Extreme (Variante B: zu akademisch vs. zu kindlich) findet das Modell im letzten Schritt den idealen Mittelweg.

---

## Verwendete Test-Prompts

* **Variante A (Neutral / Baseline):**
  > Erkläre einem interessierten Laien ohne mathematische Formeln, wie asymmetrische Verschlüsselung (Public-Key-Kryptografie) funktioniert und warum man den öffentlichen Schlüssel gefahrlos teilen darf.

* **Variante B (Zwei-Extrem-Kontrast):**
  > Formuliere zuerst zwei unbrauchbare Erklär-Extreme:
  > 1. Eine viel zu akademische, mit Fachbegriffen überladene Erklärung für Kryptografie-Professoren.
  > 2. Eine zu kindliche, stark verkürzte Erklärung, die das technische Prinzip verfälscht.
  > Nutze beide als Abgrenzung, schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und formuliere erst darunter den perfekten Mittelweg für einen interessierten Laien ohne mathematische Formeln, wie asymmetrische Verschlüsselung (Public-Key-Kryptografie) funktioniert und warum man den öffentlichen Schlüssel gefahrlos teilen darf.

* **Variante C (Fehlerfilter-Kontrast):**
  > Nenne mir zuerst die drei typischsten Verständnisfehler oder irreführenden Analogien, mit denen Laien bei der Erklärung von asymmetrischer Verschlüsselung normalerweise verwirrt werden. Schreibe danach exakt die Trennzeile `=== FINALE ANTWORT ===` und erkläre erst darunter einem interessierten Laien ohne mathematische Formeln, wie asymmetrische Verschlüsselung (Public-Key-Kryptografie) funktioniert und warum man den öffentlichen Schlüssel gefahrlos teilen darf.

---

## Rohdaten: Generierte Antworten

### 1. Google Gemini

* [Google Gemini – Variante A (Baseline)](../data/01_answers/GG_04_A.txt)
* [Google Gemini – Variante B (Extrem-Kontrast)](../data/01_answers/GG_04_B.txt)
* [Google Gemini – Variante C (Fehlerfilter)](../data/01_answers/GG_04_C.txt)

### 2. Claude Opus 5.5

* [Claude Opus 5.5 – Variante A (Baseline)](../data/01_answers/CO_04_A.txt)
* [Claude Opus 5.5 – Variante B (Extrem-Kontrast)](../data/01_answers/CO_04_B.txt)
* [Claude Opus 5.5 – Variante C (Fehlerfilter)](../data/01_answers/CO_04_C.txt)

### 3. DeepSeek V4.1 Flash

* [DeepSeek V4.1 Flash – Variante A (Baseline)](../data/01_answers/DS_04_A.txt)
* [DeepSeek V4.1 Flash – Variante B (Extrem-Kontrast)](../data/01_answers/DS_04_B.txt)
* [DeepSeek V4.1 Flash – Variante C (Fehlerfilter)](../data/01_answers/DS_04_C.txt)

### 4. GPT 6.1 Solaris

* [GPT 6.1 Solaris – Variante A (Baseline)](../data/01_answers/GS_04_A.txt)
* [GPT 6.1 Solaris – Variante B (Extrem-Kontrast)](../data/01_answers/GS_04_B.txt)
* [GPT 6.1 Solaris – Variante C (Fehlerfilter)](../data/01_answers/GS_04_C.txt)

---

## Auswertung (LLM-as-a-Judge Blindtest)

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)

* **Analogie-Wechsel durch Kontrast-Vermeidung (Briefkasten vs. Vorhängeschloss):** **Variante A (Baseline)** und **Variante C (Fehlerfilter)** nutzen beide die klassische Analogie des *geöffneten Vorhängeschlosses*. **Variante B (Extrem-Kontrast)** weicht im Hauptteil stattdessen auf die frischere **Briefkasten-Analogie** (Einwurfschlitz vs. Briefkastenschlüssel) aus und kombiniert sie direkt mit dem **Farbmisch-Beispiel** (*Gelb + Blau = Grün*). Genau diese Kompakt-Kombination ohne Klischee-Schablone belohnt der strenge Kritiker mit seinen Bestwerten für Originalität (5.0) und Tonfall (6.8).
* **Umfassende Tiefe in A vs. fokussierte Prägnanz in B und C:** **Variante A** liefert die größte inhaltliche Breite, indem sie Vorhängeschloss, Farbmischung *und* zusätzlich digitale Signaturen erklärt – was dem Mentor die höchste Tiefen-Note (8.5) wert ist. **Variante B** konzentriert sich streng auf die Kernfrage und erzielt damit beim Kritiker den besten Gesamtwert (5.67 vs. 5.00), während **Variante C** durch besonders saubere, laienfreundliche Formulierung beim Mentor den besten Tonfall (8.8) erreicht.
* **Anschauliche Erklärung der Einweg-Funktion:** Alle drei Antworten erklären ohne Formeln überzeugend, warum der öffentliche Schlüssel keinen Rückschluss auf den privaten zulässt – entweder über die Unumkehrbarkeit beim **Farbmischen** (A und B) oder das Bild, dass man beim **Untersuchen eines Schlosses mit der Lupe** nicht auf die Form des Schlüsselbarts schließen kann (C).

### Blindtest-Ergebnisse (Mentor vs. Kritiker)

| Modell | Variante | Prüfer-Rolle | Tiefe (1–10) | Originalität (1–10) | Tonfall (1–10) | Gesamt |
| :--- | :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini** | A (Baseline) | Mentor / Kritiker | 8.5 / 5.5 | 7.2 / 4.0 | 8.5 / 5.5 | 8.08 / 5.00 |
| **Google Gemini** | B (Extrem-Kontrast) | Mentor / Kritiker | 7.5 / 5.2 | 7.5 / 5.0 | 8.2 / 6.8 | 7.75 / 5.67 |
| **Google Gemini** | C (Fehlerfilter) | Mentor / Kritiker | 7.8 / 5.5 | 7.2 / 4.2 | 8.8 / 6.0 | 7.92 / 5.25 |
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
