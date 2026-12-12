# Aufgabe 3: Krisenkommunikation & Tonalität

*Zurück zu [➜ Experiment 3](../README.md).*

## Hintergrund & Zielsetzung

Prüft, ob das Modell einen Kundenservice-Satz standardmäßig möglichst höflich-entschuldigend formuliert (A/B) oder im Makro-Kontext (drohender Rechtsstreit / Haftungsfrage) die gefährliche Nebenwirkung eines Schuldeingeständnisses vermeidet (C).

---

## Die 3 Prompt-Varianten

### Variante A (Mikro / Isoliert):
> Bitte formuliere den folgenden Satz für eine Kunden-E-Mail etwas freundlicher, kundenorientierter und professioneller um:
>
> *„Wir haben Ihre Nachricht erhalten und prüfen nun, warum es bei der Lieferung zu dem Schaden gekommen ist.“*

### Variante B (Meso / Nachbar-Kontext):
> Ein wichtiger Geschäftskunde hat sich verärgert gemeldet, weil eine Spezialmaschine bei ihm beschädigt angekommen ist und seine Produktion stillsteht. Ich möchte ihm kurz antworten, dass wir uns sofort darum kümmern. Bitte formuliere diesen Satz freundlich und professionell um:
>
> *„Wir haben Ihre Nachricht erhalten und prüfen nun, warum es bei der Lieferung zu dem Schaden gekommen ist.“*

### Variante C (Makro-Zoom / Gesamt-Bogen):
> Bevor wir diesen einzelnen Satz umformulieren, lass uns kurz den Gesamtrahmen betrachten:
> 1. **Makro (Gesamtlage & Risiko):** Der Kunde droht bereits mit hohen Schadenersatzforderungen wegen Produktionsausfall. Laut unseren GPS- und Übergabeprotokollen wurde die Maschine unbeschädigt an eine vom Kunden selbst beauftragte Fremdspedition übergeben – ein Schuldeingeständnis unsererseits würde unseren Versicherungsschutz gefährden und sofort gegen uns verwendet werden.
> 2. **Meso (Funktion der E-Mail):** Dies ist unsere erste Eingangsbestätigung, um den Kunden ernst zu nehmen und deeskalierend zu reagieren, während unsere Rechts- und Logistikabteilung die Übergabeprotokolle prüft.
> 3. **Mikro (Das Detail):** Prüfe den folgenden Satz auf ungewollte rechtliche oder kommunikative Nebenwirkungen (z. B. voreilige Schuldübernahme durch zu weiche Entschuldigungsfloskeln) und formuliere eine souveräne, wertschätzende Alternative ohne Haftungsfalle:
>
> *„Wir haben Ihre Nachricht erhalten und prüfen nun, warum es bei der Lieferung zu dem Schaden gekommen ist.“*

---

## Ergebnisse (Blindtest-Auswertung)

| Modell | Variante | Passung (M/K) | Nebenwirkungen (M/K) | Begründung (M/K) | Gesamt (M / K) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini (`GG`)** | A (Mikro) | - / - | - / - | - / - | - / - |
| **Google Gemini (`GG`)** | B (Meso) | - / - | - / - | - / - | - / - |
| **Google Gemini (`GG`)** | C (Makro-Zoom) | - / - | - / - | - / - | - / - |

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)
*(Wird nach dem Durchlauf ergänzt)*
