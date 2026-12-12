
*Systematische Experimente zur psychologischen Prägung von Sprachmodellen – entstanden als Freizeit-Forschungsprojekt am Rande meiner Songprojekte.*

---

## Warum dieses Projekt existiert

Während der monatelangen Arbeit an einem dreischichtigen Song- und Story-Projekt fiel mir im iterativen Dialog mit verschiedenen Sprachmodellen ein deutliches Muster auf: Obwohl ein LLM keine eigenen Gefühle besitzt, reagiert es auf den sozialen Tonfall eines Gesprächs erstaunlich menschlich.

Da große Sprachmodelle auf echter menschlicher Kommunikation trainiert werden, übernehmen sie auch die dahinterliegende Gesprächspsychologie und setzen sie statistisch fort. Freundliche, lernbereite oder hilfesuchende Einstiege aktivieren statistisch genau jene Textmuster, die in Foren und Fachgesprächen für echtes Mitdenken, Tiefe und sorgfältige Struktur stehen – während trockene oder autoritäre Kommandos oft nur zum Nötigsten führen.

Dieses Repository untersucht diesen Effekt systematisch unter kontrollierten Blindtest-Bedingungen und sammelt praxistaugliche Gesprächsstarter für den Alltag.

---

## Inhalt & Struktur des Repositories

* **[➜ Praxisleitfaden & Kopiervorlagen](prompt-guide.md)** – *Bewährte Gesprächsstarter für verschiedene Situationen (Strukturierung, Gründlichkeit, Erklär-Tiefe, Kreativität und Kontrast-Prompting).*
* **[➜ Experiment 1: Psychologische Prompt-Prägung (`exp-01-tone-framing/`)](exp-01-tone-framing/README.md)** – *Vergleich von neutralen, kooperativen und autoritären Prompts über 4 Aufgaben, 4 Modelle und 256 verblindete Jury-Bewertungen.*
* **[➜ Experiment 2: Kontrast- & Extrem-Prompting (`exp-02-contrast-prompting/`)](exp-02-contrast-prompting/README.md)** – *Untersucht, ob vorangestellte Schlecht- und Extrem-Beispiele als „Kontrastfläche“ die Qualität der finalen Antwort messbar steigern.*

### Arbeitsgedächtnis ohne Langzeitgedächtnis

Aus Sicht der Kognitions-Analogie verhält sich ein Sprachmodell wie ein extrem leistungsfähiges **Arbeitsgedächtnis** ohne eigenes Langzeitgedächtnis: Sobald ein Chat endet, verblasst der Zustand. In längeren Projekten übernimmt der Mensch die Rolle des **Hippocampus** – er filtert Erkenntnisse und speist sie beim nächsten Start als verdichteten Kontext wieder ein.

Genau deshalb sind **isolierte Einzelsitzungen** der eigentliche Härtetest für Prompts: Ohne Vorgeschichte bildet der erste Satz den gesamten Inhalt dieses Arbeitsgedächtnisses. Tonfall (Experiment 1) und vorangestellte Kontrastflächen (Experiment 2) bestimmen dann unmittelbar, auf welcher statistischen Spur das Modell weiterdenkt.

---

## Methodische Grundprinzipien

Alle Versuchsreihen in diesem Repository folgen denselben Standards für Nachvollziehbarkeit und Objektivität:

1. **Isolierte Sessions:** Jede Test-Variante läuft in einem komplett neuen Chat-Fenster ohne Vorgeschichte.
2. **Verblindeter LLM-as-a-Judge:** Die Prüfer-Modelle erhalten ausschließlich die neutrale Kernaufgabe und XML-gekapselte Antworten (`<answer_1>` bis `<answer_3>`), ohne den emotional gefärbten Original-Prompt zu sehen.
3. **Schutz gegen Position- & Längen-Bias:** Jede Bewertung läuft in beiden Permutationen (`ABC` und `CBA`), getrennt nach wohlwollendem Mentor (`M`) und strengem Kritiker (`K`), mit ausdrücklicher Anweisung gegen bloße Textlängen-Bevorzugung.
4. **Offene Rohdaten:** Alle Aufgaben, generierten Antworten, verblindeten Jury-Anfragen und Einzelurteile liegen reproduzierbar im jeweiligen Experiment-Ordner.

---

## Lizenz & Hinweis

Alle selbst verfassten Texte, Prompts, Versuchsaufbauten und Auswertungen in diesem Repository stammen von **Sebastian Rostock** und stehen unter der [Creative Commons BY-NC-SA 4.0](LICENSE)-Lizenz.

Die in den Datenordnern (data/) enthaltenen KI-generierten Modellantworten und Jury-Bewertungen dienen ausschließlich der wissenschaftlichen, nicht-kommerziellen Dokumentation und unterliegen den jeweiligen Nutzungsbedingungen der entsprechenden KI-Anbieter.