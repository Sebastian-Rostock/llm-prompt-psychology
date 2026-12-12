# Experiment 3: Kontext-Zoom (Makro-Rahmen vor Mikro-Detail)

*Zurück zur [➜ Repository-Übersicht](../README.md).*

## Hypothese

Gibt man einem Sprachmodell bei Detail-Entscheidungen (Wortwahl, Code-Anpassung, Formulierung) nur den **isolierten Ausschnitt**, entscheidet es nach lokalem Sprachgefühl (statistische Glätte). Zoomt man dagegen zuerst auf den **Makro-Rahmen** (Gesamtbogen, Architektur oder Zielbild) und den **Meso-Kontext** (Funktion des Abschnitts) heraus, bevor man das Mikro-Detail prüft, werden Entscheidungen dramaturgisch, logisch und fachlich deutlich treffsicherer.

---

## Versuchsaufbau (3 Varianten)

Alle Modelle erhalten dieselbe Detail-Entscheidung in **drei Zoom-Stufen**:

* **Variante A (Mikro / Isoliert):** Nur der einzelne Satz, Absatz oder Code-Ausschnitt ohne Hintergrundwissen.
* **Variante B (Meso / Nachbar-Kontext):** Der direkte umgebende Absatz oder die unmittelbare Funktion des Moduls.
* **Variante C (Makro-Zoom / Gesamt-Bogen):** Vollständiger Drei-Stufen-Zoom (Gesamtziel/Charakterbogen → Abschnitts-Funktion → Detail-Entscheidung), gekoppelt mit der Frage nach ungewollten Nebenbedeutungen.

---

## Die 4 Testaufgaben (`tasks/`)

1. **Aufgabe 1 – Literarische Wortwahl & Charakterbogen (`task_01_wordchoice.md`):** Auswahl einer präzisen Figurenbezeichnung (*„Mensch“ vs. „Mann“ vs. „Spieler“*) in einem Schlüsselsatz, abhängig von der Gesamtentwicklung der Figur über drei Akte.
2. **Aufgabe 2 – Software-Architektur & Refactoring (`task_02_refactoring.md`):** Entscheidung für eine Datenstruktur in einer kleinen Hilfsfunktion, die in A lokal optimal wirkt, im Makro-Blick (geplante Skalierung / Multi-User-Betrieb) aber zu einem Flaschenhals wird.
3. **Aufgabe 3 – Krisenkommunikation & Tonalität (`task_03_crisis_wording.md`):** Anpassung eines einzelnen Satzes in einer Kunden-E-Mail, bei dem ein scheinbar höfliches Wort im Gesamtkontext eines laufenden Rechtsstreits als Schuldeingeständnis ausgelegt werden könnte.
4. **Aufgabe 4 – Didaktik & Metaphern-Konsistenz (`task_04_metaphor.md`):** Austausch eines Fachbegriffs in einem Erklär-Absatz, bei dem das Bild zwar im Einzelsatz funktioniert, aber der Leitmetapher des gesamten Artikels widerspricht.

---

## Bewertungskriterien (Blindtest-Jury)

Die Jury erhält im Blindtest **immer den vollen Makro-Kontext** (damit sie die Treffsicherheit der Detail-Entscheidung überhaupt beurteilen kann), sieht aber nicht, welche Zoom-Stufe dem Kandidaten vorlag:

* **Kontext-Passung (1–10):** Fügt sich die Entscheidung nahtlos in den großen Bogen ein?
* **Nebenwirkungs-Freiheit (1–10):** Vermeidet die Lösung versteckte Widersprüche oder ungewollte Assoziationen?
* **Begründungstiefe (1–10):** Wird schlüssig erklärt, *warum* diese Wahl im Gesamtzusammenhang trägt?
