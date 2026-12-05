# Woordjes – Vokabeltrainer Niederländisch ↔ Deutsch

Karteikarten-App für den Niederländischunterricht. Läuft auf iPhone, Android, Mac und Windows –
ohne App Store, ohne Konto und ohne Server.

**App öffnen:** https://woordjes.de

<p>
  <img src="docs/screenshots/hauptmenue.png" width="190" alt="Hauptmenü mit aufgeklappter Liste">
  <img src="docs/screenshots/karte-vorne.png" width="190" alt="Karteikarte, Vorderseite">
  <img src="docs/screenshots/karte-hinten.png" width="190" alt="Karteikarte, aufgedeckt, mit Notiz">
  <img src="docs/screenshots/auswertung.png" width="190" alt="Auswertung nach einer Runde">
</p>
<p>
  <img src="docs/screenshots/lektionen.png" width="190" alt="Mehrere Lektionen auswählen">
  <img src="docs/screenshots/importieren.png" width="190" alt="Menü „Liste importieren“">
  <img src="docs/screenshots/menue.png" width="190" alt="Menü einer Liste: Bearbeiten, Teilen, Löschen">
  <img src="docs/screenshots/teilen.png" width="190" alt="Liste als Link teilen">
  <img src="docs/screenshots/bearbeiten.png" width="190" alt="Liste bearbeiten">
</p>
<p>
  <img src="docs/screenshots/hauptmenue-dunkel.png" width="190" alt="Hauptmenü im dunklen Modus">
  <img src="docs/screenshots/karte-dunkel.png" width="190" alt="Karteikarte im dunklen Modus">
</p>

## Für Schülerinnen und Schüler

1. **woordjes.de** öffnen und installieren – Anleitungen mit Bildern für
   [iPhone](docs/anleitung/woordjes-anleitung-ios.pdf), [Android](docs/anleitung/woordjes-anleitung-android.pdf),
   [Mac](docs/anleitung/woordjes-anleitung-macos.pdf) und [Windows](docs/anleitung/woordjes-anleitung-windows.pdf).
2. Neue Lektion von der Lehrkraft: Link in Teams antippen.
   Auf iPhone und Mac zusätzlich „Link kopieren“ → in der App oben rechts
   **Liste importieren → Aus Link importieren** → einfügen.
3. Liste antippen, Lektionen wählen (auch mehrere), **Los!** – Karte antippen und mit **✓ Gewusst** oder **✗ Nicht gewusst** bewerten.

Eine Vokabel ist **sicher**, wenn sie dreimal hintereinander gewusst wurde.

## Für Lehrkräfte

1. Vokabeln in die [Excel-Vorlage](woordjes-vorlage.xlsx) eintragen. **Jedes Tabellenblatt ist eine Lektion**, der Blattname wird zum Lektionsnamen.

   | Niederländisch | Deutsch | Beispielsatz Niederländisch | Beispielsatz Deutsch | Notiz |
   |---|---|---|---|---|
   | gaan | gehen | Hij is naar huis gegaan. | Er ist nach Hause gegangen. | ging – gegaan |

   Die Überschrift in A1 legt die Sprache fest (z. B. *Englisch* oder *Lobbericher Platt*). Beispielsätze und Notiz sind optional.
   Ältere Dateien mit der Spalte *Lektion* funktionieren weiterhin.
2. Als **.xlsx** speichern (CSV geht auch). Der Dateiname wird zum Namen der Liste.
3. In der App **Liste importieren → Aus Datei importieren**.
4. Bei der Liste **⋯ → Als Link teilen**, auf Wunsch nur einzelne Lektionen, und in Teams einfügen.
   Ein Link mit demselben Listennamen ergänzt bei den Schülern die vorhandene Liste – der Lernstand bleibt.
5. Neue Lektionen: **⋯ → Aus Datei ergänzen**. Korrekturen: **⋯ → Bearbeiten**.

Die Änderungen je Version stehen im [CHANGELOG](CHANGELOG.md).

## Datenschutz und Sicherheit

- **Keine Konten, kein Tracking, keine Cookies.** Der Lernstand liegt nur auf dem jeweiligen Gerät.
- Die Vokabelliste steckt komprimiert im Link (nach dem `#`). Dieser Teil wird nie an den Webserver übertragen.
- Eine Content-Security-Policy verhindert, dass die App Daten an fremde Server sendet oder fremden Code lädt.
- Keine externen Bibliotheken; auch der Excel-Import ist eingebaut. Dateien und Links werden auf Größe begrenzt geprüft, Inhalte immer nur als Text angezeigt.

## Urheberrecht

Dieses Repository enthält **keine Vokabeln aus Lehrwerken**. Vokabellisten werden nur innerhalb der
Klasse geteilt und gehören **nicht** in dieses Repository.

## Technik

Eine HTML-Datei (Progressive Web App) mit Service Worker für den Offline-Betrieb, gehostet über GitHub Pages.
`tools/anleitungen.py` erzeugt die PDF-Anleitungen neu.

**Update veröffentlichen:** Dateien ändern und in `sw.js` die Versionsnummer in
`const CACHE = 'woordjes-…'` erhöhen, sonst sehen Geräte noch die alte Version.

## Lizenz

© 2026 · Alle Rechte vorbehalten – siehe [LICENSE](LICENSE).
Die App unter woordjes.de darf jede und jeder kostenlos nutzen.
