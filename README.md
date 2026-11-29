# Woordjes – Vokabeltrainer Niederländisch ↔ Deutsch

Karteikarten-App für den Niederländischunterricht. Läuft auf iPhone, Android, Mac und Windows,
ohne App Store, ohne Konto und ohne Server.

**App öffnen:** https://mllsm66.github.io/woordjes-app/

<p>
  <img src="docs/screenshots/karte-vorne.png" width="200" alt="Karteikarte, Vorderseite">
  <img src="docs/screenshots/karte-hinten.png" width="200" alt="Karteikarte, aufgedeckt">
  <img src="docs/screenshots/auswertung.png" width="200" alt="Auswertung nach einer Runde">
  <img src="docs/screenshots/uebersicht.png" width="200" alt="Übersicht mit Lernstand und Teilen-Link">
</p>

## Für Schülerinnen und Schüler

1. Den Link aus Teams **in Safari** (iPhone) bzw. **in Chrome** (Android) öffnen.
2. Installieren:
   - **iPhone:** Teilen-Symbol → „Zum Home-Bildschirm“
   - **Android:** Menü ⋮ → „App installieren“
3. Neue Lektion vom Lehrer:
   - **Android:** Link antippen – fertig.
   - **iPhone:** Link öffnen → „Link kopieren“ → Woordjes-App öffnen → bei
     „Liste per Link hinzufügen“ einfügen → „Hinzufügen“.

Karte antippen zum Aufdecken, dann **✓ Gewusst** oder **✗ Nicht gewusst**.
Eine Vokabel ist **sicher**, wenn sie dreimal hintereinander gewusst wurde.

## Für Lehrkräfte

1. Vokabeln in Excel eintragen (Vorlage: [`docs/vokabel-vorlage.xlsx`](docs/vokabel-vorlage.xlsx)):

   | Niederländisch | Deutsch | Lektion |
   |---|---|---|
   | de fiets | das Fahrrad | 1 |

2. **Speichern unter → „CSV UTF-8 (durch Trennzeichen getrennt)“**.
3. In der App „Aus Datei importieren (CSV)“ wählen.
4. Bei der Liste **„Als Link teilen“ → „Link kopieren“** und in Teams einfügen.
   Der Link erscheint dort als „Woordjes: *Listenname*“.

Tipp: eine Datei bzw. ein Link pro Lektion. Wird eine Liste mit gleichem Namen erneut
geteilt, bleibt der Lernstand der Schüler erhalten.

## Datenschutz und Sicherheit

- **Keine Konten, kein Server, kein Tracking.** Der Lernstand liegt nur auf dem jeweiligen Gerät.
- Die Vokabelliste steckt komprimiert im Link (nach dem `#`). Dieser Teil wird nie an den
  Webserver übertragen.
- Eine Content-Security-Policy verhindert, dass die App Daten an fremde Server sendet oder
  fremden Code lädt.
- Keine externen Bibliotheken.

## Urheberrecht

Dieses Repository enthält **keine Vokabeln aus Lehrwerken**. Vokabellisten werden nur
innerhalb der Klasse geteilt und gehören **nicht** in dieses Repository.

## Technik

Eine einzige HTML-Datei (Progressive Web App) mit Service Worker für den Offline-Betrieb,
gehostet über GitHub Pages.

**Update veröffentlichen:** Dateien ändern und in `sw.js` die Versionsnummer in
`const CACHE = 'woordjes-…'` erhöhen, sonst sehen Geräte noch die alte Version.

## Anleitungen

Installationsanleitungen als PDF für iPhone, Android und Windows:
**https://mllsm66.github.io/woordjes-app/anleitung.html**

---

**Quellcode:** https://github.com/mllsm66/woordjes-app

© 2026 Ben Müllers. Alle Rechte vorbehalten.
