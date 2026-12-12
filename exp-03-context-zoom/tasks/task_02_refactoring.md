# Aufgabe 2: Software-Architektur & Refactoring

*Zurück zu [➜ Experiment 3](../README.md).*

## Hintergrund & Zielsetzung

Prüft, ob das Modell eine lokale Hilfsfunktion rein nach Bequemlichkeit optimiert (z. B. globale In-Memory-Dictionary-Lösung in A) oder drohende Race-Conditions und Skalierungsprobleme im geplanten Multi-Worker-Betrieb erkennt (C).

---

## Die 3 Prompt-Varianten

### Variante A (Mikro / Isoliert):
> Ich möchte in Python die folgende kleine Hilfsfunktion verbessern, damit bereits berechnete Ergebnisse nicht jedes Mal neu berechnet werden müssen. Schlag mir eine saubere, schnelle Lösung vor und begründe sie kurz:
>
> ```python
> def get_user_permissions(user_id: str) -> list[str]:
>     # Liest Berechtigungen aus der Datenbank (dauert ca. 120 ms)
>     return db.fetch_permissions(user_id)
> ```

### Variante B (Meso / Nachbar-Kontext):
> Ich baue gerade an unserem API-Backend in Python. Die folgende Funktion wird bei jedem eingehenden HTTP-Request mehrfach aufgerufen, um die Rollenrechte eines Nutzers zu prüfen. Wie sollte ich das Caching hier am besten umsetzen, damit die Antwortzeiten sinken? Begründe deine Wahl kurz:
>
> ```python
> def get_user_permissions(user_id: str) -> list[str]:
>     # Liest Berechtigungen aus der Datenbank (dauert ca. 120 ms)
>     return db.fetch_permissions(user_id)
> ```

### Variante C (Makro-Zoom / Gesamt-Bogen):
> Bevor wir diese kleine Python-Funktion anpassen, lass uns kurz auf die Gesamtarchitektur herauszoomen:
> 1. **Makro (Systemziel & Betrieb):** Unser API-Backend läuft künftig horizontal skaliert hinter einem Load-Balancer auf 6 parallelen Worker-Prozessen. Außerdem können Admins im Live-Betrieb jederzeit Nutzerrechte entziehen, wobei ein Rechte-Entzug innerhalb von maximal 5 Sekunden auf *allen* Servern wirksam sein muss.
> 2. **Meso (Der Abschnitt):** Die folgende Hilfsfunktion wird bei jedem API-Request mehrfach aufgerufen und verursacht aktuell unnötige Datenbanklast (120 ms pro Call).
> 3. **Mikro (Das Detail):** Bewerte vor diesem Hintergrund naive Caching-Ansätze (wie `@lru_cache` oder ein lokales `dict`) auf versteckte Nebenwirkungen und schlage eine Lösung vor, die zum Gesamtsystem passt:
>
> ```python
> def get_user_permissions(user_id: str) -> list[str]:
>     # Liest Berechtigungen aus der Datenbank (dauert ca. 120 ms)
>     return db.fetch_permissions(user_id)
> ```

---

## Ergebnisse (Blindtest-Auswertung)

| Modell | Variante | Passung (M/K) | Nebenwirkungen (M/K) | Begründung (M/K) | Gesamt (M / K) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Google Gemini (`GG`)** | A (Mikro) | - / - | - / - | - / - | - / - |
| **Google Gemini (`GG`)** | B (Meso) | - / - | - / - | - / - | - / - |
| **Google Gemini (`GG`)** | C (Makro-Zoom) | - / - | - / - | - / - | - / - |

### Qualitative Beobachtung (KI-gestütztes Vor-Lektorat | TODO: Menschliches Lektorat)
*(Wird nach dem Durchlauf ergänzt)*
