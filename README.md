# GitHub to Discord Link

Ein schlankes Desktop-Tool, das GitHub-Issue-Links in kompakte Markdown-Hyperlinks für Discord umwandelt.

## Funktionen

- **Einzellink-Modus:** Wandelt eine GitHub-Issue-URL in das Format `[#123](https://github.com/...)` um und kopiert das Ergebnis automatisch in die Zwischenablage.
- **Listen-Modus:** Sammelt mehrere Issue-Links hintereinander, verbindet sie kommagetrennt und ermöglicht das Kopieren der gesamten Liste mit einem Klick.
- **Tastatur-Unterstützung:** Bestätigen mit `Enter` löst die Aktion direkt aus.
- **Sofortiges Feedback:** Integrierte Statusanzeige für erfolgreiche Kopiervorgänge und ungültige Eingaben ohne störende Popup-Fenster.
- **Modernes Design:** Aufgeräumtes, dunkles Slate-Interface auf Basis von Standard-Tkinter ohne externe UI-Abhängigkeiten.

## Voraussetzungen

- Python 3.10 oder neuer (für `list[str]` / `str | None` Type-Hints)
- Standardbibliothek (`tkinter`, `re`) – keine zusätzlichen Pakete erforderlich

## Installation & Start

1. Repository klonen oder `main.py` herunterladen:
   ```bash
   git clone <repository-url>
   cd githublinktransformer
