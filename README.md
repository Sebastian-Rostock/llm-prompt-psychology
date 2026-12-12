*Systematische Experimente zur psychologischen Prägung von Sprachmodellen – entstanden als Freizeit-Forschungsprojekt am Rande meiner Songprojekte.*

---

## Warum dieses Projekt existiert

Während der monatelangen Arbeit an einem dreischichtigen Song- und Story-Projekt fiel mir im iterativen Dialog mit verschiedenen Sprachmodellen ein deutliches Muster auf: Obwohl ein LLM keine eigenen Gefühle besitzt, reagiert es auf den sozialen Tonfall eines Gesprächs erstaunlich menschlich.

Da große Sprachmodelle auf echter menschlicher Kommunikation trainiert werden, übernehmen sie auch die dahinterliegende Gesprächspsychologie und setzen sie statistisch fort. Freundliche, lernbereite oder hilfesuchende Einstiege aktivieren statistisch genau jene Textmuster, die in Foren und Fachgesprächen für echtes Mitdenken, Tiefe und sorgfältige Struktur stehen – während trockene oder autoritäre Kommandos oft nur zum Nötigsten führen.

Dieses Repository untersucht diesen Effekt systematisch unter kontrollierten Blindtest-Bedingungen und sammelt praxistaugliche Gesprächsstarter für den Alltag.

---

## Inhalt & Struktur des Repositories

* **[➜ Praxisleitfaden & Kopiervorlagen](prompt-guide.md)** – *Bewährte Gesprächsstarter für verschiedene Situationen (Tonfall-Prägung, Kontrast-Prompting, Kontext-Zoom, Verständnis-Spiegelung, Gewinn-Verlust-Bilanz & Black-Box-Lesertest).*
* **[➜ Experiment 1: Psychologische Prompt-Prägung (`exp-01-tone-framing/`)](exp-01-tone-framing/README.md)** – *Vergleich von neutralen (`A`), kooperativen (`B`) und autoritären (`C`) Prompts über 4 Aufgaben.* *(Phase 1 für Google Gemini abgeschlossen: `B` gewinnt klar mit `9.08 / 7.92` vs. `A: 8.46 / 6.62` & `C: 7.96 / 5.38`.)*
* **[➜ Experiment 2: Kontrast- & Extrem-Prompting (`exp-02-contrast-prompting/`)](exp-02-contrast-prompting/README.md)** – *Untersucht, ob vorangestellte Extrem- (`B`) und Fehler-Beispiele (`C`) als „Kontrastfläche“ die Qualität der finalen Antwort messbar steigern.* *(Phase 1 für Google Gemini abgeschlossen: `B` gewinnt gesamt mit `8.17 / 5.77` vs. `A: 7.23 / 4.65` – stark bei Kreativität/Dialog, Sättigung bei tiefer Facharchitektur.)*
* **[➜ Experiment 3: Kontext-Zoom (`exp-03-context-zoom/`)](exp-03-context-zoom/README.md)** – *Prüft, ob Detail-Entscheidungen (Wortwahl, Code-Refactoring, Krisenkommunikation, Leitmetaphern) treffsicherer werden, wenn man erst auf den Makro-Rahmen herauszoomt (`C`) statt nur den isolierten Ausschnitt zu bewerten (`A`).* *(Versuchsaufbau, Aufgaben & Skripte vorbereitet.)*

### Arbeitsgedächtnis ohne Langzeitgedächtnis

Aus Sicht der Kognitions-Analogie verhält sich ein Sprachmodell wie ein extrem leistungsfähiges **Arbeitsgedächtnis** ohne eigenes Langzeitgedächtnis: Sobald ein Chat endet, verblasst der Zustand. In längeren Projekten übernimmt der Mensch die Rolle des **Hippocampus** – er filtert Erkenntnisse und speist sie beim nächsten Start als verdichteten Kontext wieder ein.

Gleichzeitig fungiert ein LLM als **Black-Box-Lesersimulator mit Reset-Knopf**: Weil es ohne Erinnerung arbeitet, lässt sich an ihm testen, welche Deutungen eine bestimmte Wortwahl oder Kontrastfläche im unmittelbaren Kontextfenster auslöst.

Genau deshalb sind **isolierte Einzelsitzungen** der eigentliche Härtetest für Prompts: Ohne Vorgeschichte bildet der erste Satz den gesamten Inhalt dieses Arbeitsgedächtnisses. Tonfall (Experiment 1), vorangestellte Kontrastflächen (Experiment 2) und der gewählte Kontext-Maßstab (Experiment 3) bestimmen dann unmittelbar, auf welcher statistischen Spur das Modell weiterdenkt.

---

## Methodische Grundprinzipien

Alle Versuchsreihen in diesem Repository folgen denselben Standards für Nachvollziehbarkeit und Objektivität:

1. **Isolierte Sessions:** Jede Test-Variante läuft in einem komplett neuen Chat-Fenster ohne Vorgeschichte.
2. **Verblindeter LLM-as-a-Judge:** Die Prüfer-Modelle erhalten ausschließlich den neutralen bzw. verbindlichen Referenz-Rahmen und XML-gekapselte Antworten (`<answer_1>` bis `<answer_3>`), ohne die ursprüngliche Prompt-Variante zu kennen.
3. **Schutz gegen Position- & Längen-Bias:** Jede Bewertung läuft in beiden Permutationen (`ABC` und `CBA`), getrennt nach wohlwollendem Mentor (`M`) und strengem Kritiker (`K`), mit ausdrücklicher Anweisung gegen bloße Textlängen-Bevorzugung.
4. **Zweistufiges Lektorat:** Ergänzend zu den quantitativen Jury-Noten durchläuft jede Aufgabe ein transparent gekennzeichnetes **KI-gestütztes Vor-Lektorat** mit anschließender **menschlicher Endkontrolle**, um subtile fachliche oder dramaturgische Nuancen abzusichern.
5. **Offene Rohdaten:** Alle Aufgaben, generierten Antworten, verblindeten Jury-Anfragen und Einzelurteile liegen reproduzierbar im jeweiligen Experiment-Ordner.

---

## Lizenz & Hinweis

Alle selbst verfassten Texte, Prompts, Versuchsaufbauten und Auswertungen in diesem Repository stammen von **Sebastian Rostock** und stehen unter der [Creative Commons BY-NC-SA 4.0](LICENSE)-Lizenz.

Die in den Datenordnern (`data/`) enthaltenen KI-generierten Modellantworten und Jury-Bewertungen dienen ausschließlich der wissenschaftlichen, nicht-kommerziellen Dokumentation und unterliegen den jeweiligen Nutzungsbedingungen der entsprechenden KI-Anbieter.
