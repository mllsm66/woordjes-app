"""Erzeugt docs/anleitung/*.pdf neu. Aufruf: python3 tools/anleitungen.py . (benötigt playwright + Chrome)."""
import base64, pathlib, sys
from playwright.sync_api import sync_playwright

REPO = pathlib.Path(sys.argv[1])
IMG = REPO / 'docs/anleitung/img'
URL = 'woordjes.de'

def img(name):
    return 'data:image/png;base64,' + base64.b64encode((IMG / name if (IMG / name).exists() else REPO / name).read_bytes()).decode()

# Generische Symbole (keine Apple-/Google-/Microsoft-Grafiken)
S = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
G = {
 'share': f'<svg viewBox="0 0 24 24" {S}><path d="M12 3v12M8 7l4-4 4 4"/><path d="M8 10H6.5A1.5 1.5 0 0 0 5 11.5v8A1.5 1.5 0 0 0 6.5 21h11a1.5 1.5 0 0 0 1.5-1.5v-8a1.5 1.5 0 0 0-1.5-1.5H16"/></svg>',
 'dots':  '<svg viewBox="0 0 24 24"><circle cx="6" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="18" cy="12" r="1.8" fill="currentColor"/></svg>',
 'vdots': '<svg viewBox="0 0 24 24"><circle cx="12" cy="6" r="1.8" fill="currentColor"/><circle cx="12" cy="12" r="1.8" fill="currentColor"/><circle cx="12" cy="18" r="1.8" fill="currentColor"/></svg>',
 'plus':  f'<svg viewBox="0 0 24 24" {S}><rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8.5v7M8.5 12h7"/></svg>',
 'appin': f'<svg viewBox="0 0 24 24" {S}><rect x="3" y="5" width="13" height="13" rx="2.5"/><path d="M19.5 9v6M16.5 12h6"/></svg>',
 'down':  f'<svg viewBox="0 0 24 24" {S}><rect x="4" y="3" width="16" height="18" rx="3"/><path d="M12 7v8M8.5 11.5 12 15l3.5-3.5"/></svg>',
 'copy':  f'<svg viewBox="0 0 24 24" {S}><rect x="8" y="8" width="12" height="12" rx="2.5"/><path d="M16 8V6.5A2.5 2.5 0 0 0 13.5 4h-7A2.5 2.5 0 0 0 4 6.5v7A2.5 2.5 0 0 0 6.5 16H8"/></svg>',
 'link':  f'<svg viewBox="0 0 24 24" {S}><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
 'check': f'<svg viewBox="0 0 24 24" {S}><path d="m5 12.5 4.5 4.5L19 7.5"/></svg>',
}
def key(label, glyph=None, primary=False):
    g = f'<span class="g">{G[glyph]}</span>' if glyph else ''
    return f'<span class="key{" pri" if primary else ""}">{g}{label}</span>'

GUIDES = {
 'ios': dict(
  title='Woordjes auf dem iPhone installieren', device='iPhone & iPad',
  browser='Safari', lead='Dauert eine Minute. Kein App Store, kein Konto, keine Anmeldung.',
  install=[
   ('Safari öffnen', f'Gib oben die Adresse <b>{URL}</b> ein. Am zuverlässigsten klappt die Installation mit Safari.', key('Safari')),
   ('Menü öffnen', 'Tippe auf die drei Punkte neben der Adressleiste und dann auf „Teilen“. Auf älteren iPhones gibt es das Teilen-Symbol direkt unten in der Leiste.', key('', 'dots') + key('Teilen', 'share')),
   ('„Zum Home-Bildschirm“ wählen', 'Etwas nach unten scrollen. Fehlt der Eintrag, ganz unten auf „Aktionen bearbeiten“ tippen und ihn hinzufügen.', key('Zum Home-Bildschirm', 'plus')),
   ('Hinzufügen', '„Als Web-App öffnen“ eingeschaltet lassen und oben rechts auf „Hinzufügen“ tippen.', key('Hinzufügen', primary=True)),
   ('Woordjes starten', 'Das gelbe Woordjes-Symbol liegt jetzt auf deinem Home-Bildschirm. Öffne die App ab jetzt immer darüber, nicht über Safari.', key('Fertig', 'check')),
  ],
  lists=[
   ('Link in Teams antippen', 'Deine Lehrkraft schickt pro Lektion einen Link, z. B. „Woordjes: Lektion 3“. Öffnet sich die Seite innerhalb von Teams, sie über das Menü in Safari öffnen.', key('Woordjes: Lektion 3', 'link')),
   ('„Link kopieren“ tippen', 'Es erscheint die Seite „Neue Liste“. Auf dem iPhone haben Safari und die App getrennte Speicher, deshalb kommt die Liste über diesen Zwischenschritt in die App.', key('Link kopieren', 'copy', True)),
   ('In der App einfügen', 'Woordjes vom Home-Bildschirm öffnen. Oben rechts „Liste importieren“ → „Aus Link importieren“, den Link einfügen und auf „Hinzufügen“ tippen.', key('Liste importieren', 'plus')),
  ],
  shots=[('ios-linkseite.png', 'Diese Seite erscheint nach dem Antippen des Links'), ('einfuegen.png', 'Hier in der App einfügen')],
  notes=['Dein Lernstand ist nur auf diesem Gerät gespeichert.',
         '<b>Woordjes-Symbol nicht löschen:</b> Damit wird auch dein Lernstand gelöscht.',
         'Eine Liste erneut hinzufügen ist kein Problem: Dein Fortschritt bleibt erhalten.',
         'Woordjes funktioniert auch ohne Internet.']),
 'android': dict(
  title='Woordjes auf Android installieren', device='Android-Smartphone & Tablet',
  browser='Chrome', lead='Dauert eine Minute. Kein Play Store, kein Konto, keine Anmeldung.',
  install=[
   ('Chrome öffnen', f'Gib oben die Adresse <b>{URL}</b> ein.', key('Chrome')),
   ('Installieren antippen', 'Oft erscheint direkt ein Hinweis „App installieren“, oder Woordjes zeigt einen gelben Button „Als App installieren“. Dann einfach antippen und bei Schritt 4 weitermachen.', key('Als App installieren', primary=True)),
   ('Sonst: über das Menü', 'Tippe oben rechts auf die drei Punkte und wähle „Zum Startbildschirm hinzufügen“, dann „Installieren“.', key('', 'vdots') + key('Zum Startbildschirm hinzufügen', 'plus')),
   ('Bestätigen', 'Auf „Installieren“ tippen. Woordjes erscheint auf dem Startbildschirm und in der App-Übersicht.', key('Installieren', primary=True)),
  ],
  lists=[
   ('Link in Teams antippen', 'Deine Lehrkraft schickt pro Lektion einen Link, z. B. „Woordjes: Lektion 3“. Beim Antippen wird die Liste automatisch hinzugefügt.', key('Woordjes: Lektion 3', 'link')),
   ('Woordjes öffnen', 'Die neue Liste steht in der Übersicht, und du kannst direkt mit „Neue Runde“ loslegen.', key('Neue Runde', primary=True)),
   ('Falls die Liste fehlt', 'Den Link in Teams lange drücken und kopieren. Dann in Woordjes: Oben rechts „Liste importieren“ → „Aus Link importieren“, den Link einfügen und auf „Hinzufügen“ tippen.', key('Liste importieren', 'plus')),
  ],
  shots=[('liste.png', 'So sieht eine Liste in der App aus'), ('einfuegen.png', 'Hier einfügen, falls nötig')],
  notes=['Dein Lernstand ist nur auf diesem Gerät gespeichert.',
         'Am besten immer Chrome verwenden. Andere Browser haben einen eigenen Speicher.',
         '<b>„Browserdaten löschen“ in Chrome löscht auch deinen Lernstand.</b>',
         'Woordjes funktioniert auch ohne Internet.']),
 'macos': dict(
  title='Woordjes auf dem Mac installieren', device='Mac mit Safari',
  browser='Safari', lead='Dauert eine Minute. Kein App Store, kein Konto. Voraussetzung: macOS Sonoma 14 oder neuer.',
  install=[
   ('Safari öffnen', f'Gib oben die Adresse <b>{URL}</b> ein.', key('Safari')),
   ('Zum Dock hinzufügen', 'In der Menüleiste auf „Ablage“ klicken und „Zum Dock hinzufügen …“ wählen. Alternativ: Teilen-Symbol in der Symbolleiste → „Zum Dock hinzufügen“.', key('Ablage') + key('Zum Dock hinzufügen', 'plus')),
   ('Hinzufügen', 'Den Namen „Woordjes“ lassen und auf „Hinzufügen“ klicken.', key('Hinzufügen', primary=True)),
   ('Woordjes starten', 'Die App liegt jetzt im Dock und im Ordner „Programme“ deines Benutzerordners. Ab jetzt immer darüber öffnen.', key('Fertig', 'check')),
  ],
  lists=[
   ('Link in Teams anklicken', 'Deine Lehrkraft schickt pro Lektion einen Link, z. B. „Woordjes: Lektion 3“. Er öffnet sich in Safari.', key('Woordjes: Lektion 3', 'link')),
   ('„Link kopieren“ klicken', 'Es erscheint die Seite „Neue Liste“. Die Web-App im Dock hat einen eigenen Speicher, getrennt von Safari – deshalb dieser Zwischenschritt.', key('Link kopieren', 'copy', True)),
   ('In der App einfügen', 'Woordjes im Dock öffnen. Oben rechts „Liste importieren“ → „Aus Link importieren“, mit ⌘V einfügen und auf „Hinzufügen“ klicken.', key('⌘ V')),
  ],
  shots=[('ios-linkseite.png', 'Diese Seite erscheint nach dem Klick auf den Link'), ('einfuegen.png', 'Hier in der App einfügen')],
  notes=['Mit Google Chrome oder Microsoft Edge auf dem Mac geht es wie unter Windows: Install-Symbol rechts in der Adressleiste.',
         'Dein Lernstand ist nur in dieser Web-App gespeichert, nicht in Safari.',
         '<b>Web-App löschen</b> (Programme-Ordner) löscht auch deinen Lernstand.',
         'Woordjes funktioniert auch ohne Internet.']),
 'windows': dict(
  title='Woordjes unter Windows installieren', device='Windows-PC & Laptop',
  browser='Microsoft Edge', lead='Dauert eine Minute. Kein Store, kein Konto, keine Anmeldung.',
  install=[
   ('Microsoft Edge öffnen', f'Gib oben die Adresse <b>{URL}</b> ein. Edge ist auf jedem Windows-PC vorinstalliert.', key('Edge')),
   ('Installieren', 'Rechts in der Adressleiste erscheint das Symbol „App verfügbar“. Darauf klicken und „Installieren“ wählen.', key('App verfügbar', 'appin')),
   ('Oder über das Menü', 'Oben rechts auf die drei Punkte, dann „Apps“ und „Diese Website als App installieren“.', key('', 'dots') + key('Apps')),
   ('Anheften', 'Im Fenster danach kannst du Woordjes an die Taskleiste oder an Start anheften. Ab dann startet die App wie jedes andere Programm.', key('Fertig', 'check')),
  ],
  lists=[
   ('Link in Teams anklicken', 'Deine Lehrkraft schickt pro Lektion einen Link, z. B. „Woordjes: Lektion 3“. Öffnet er sich in Edge, ist die Liste automatisch in der App.', key('Woordjes: Lektion 3', 'link')),
   ('Falls die Liste fehlt', 'Das passiert, wenn ein anderer Browser der Standard ist. Rechtsklick auf den Link, „Link kopieren“. Dann in Woordjes oben rechts „Liste importieren“ → „Aus Link importieren“ und mit Strg+V einfügen.', key('Strg + V')),
   ('Hinzufügen', 'Auf „Hinzufügen“ klicken. Die Liste erscheint in der Übersicht.', key('Hinzufügen', primary=True)),
  ],
  shots=[('liste.png', 'So sieht eine Liste in der App aus'), ('einfuegen.png', 'Hier einfügen, falls nötig')],
  notes=['Mit Google Chrome geht es genauso: Install-Symbol rechts in der Adressleiste.',
         'Immer denselben Browser verwenden, mit dem du installiert hast.',
         'Deinstallieren: in der App oben auf „⋯“ und „Deinstallieren“, oder Windows-Einstellungen → Apps.',
         'Dein Lernstand ist nur auf diesem PC gespeichert.']),
}

LEARN = [
 ('Runde starten', 'Eine Liste antippen, damit sie aufklappt. Lektion, Anzahl der Karten und Richtung wählen, dann „Los!“.', key('Los!', primary=True)),
 ('Karte aufdecken', 'Überlege dir die Übersetzung und tippe dann auf die Karte. Oben siehst du, zum wievielten Mal die Vokabel dran ist.', key('Antippen')),
 ('Ehrlich bewerten', 'Wusstest du es? Dann „Gewusst“, sonst „Nicht gewusst“. Eine Vokabel ist <b>sicher</b>, wenn du sie dreimal hintereinander gewusst hast.', key('✗ Nicht gewusst') + key('✓ Gewusst')),
 ('Auswertung', 'Am Ende siehst du dein Ergebnis und kannst die falschen Karten direkt wiederholen. Mit „Zurück zum Hauptmenü“ kannst du jederzeit aufhören und später weitermachen.', key('Falsche wiederholen', primary=True)),
]

CSS = """
@page{size:A4;margin:14mm 16mm 18mm}
*{box-sizing:border-box}
body{margin:0;font:10.5pt/1.45 'Fira Sans',sans-serif;color:#1c1c1e;-webkit-print-color-adjust:exact;print-color-adjust:exact}
header{display:flex;align-items:center;gap:12px;margin-bottom:5mm}
header img{width:40px;height:40px;border-radius:9px}
.brand{font-weight:700;font-size:11pt}.brand span{display:block;font-weight:500;color:#5f5f66;font-size:9.5pt}
h1{font-size:25pt;line-height:1.1;letter-spacing:-.4px;margin:0 0 2mm}
.lead{font-size:12pt;color:#3a3a3c;margin:0 0 5mm}
.url{display:flex;align-items:center;gap:10px;background:#fef9c3;border:1.5px solid #facc15;border-radius:12px;padding:10px 14px;margin-bottom:6mm}
.url small{color:#854d0e;font-weight:600;font-size:9pt;text-transform:uppercase;letter-spacing:.06em}
.url b{font-size:15pt;letter-spacing:-.2px}
h2{font-size:14pt;margin:0 0 3mm;display:flex;align-items:baseline;gap:8px}
h2 small{font-size:9.5pt;font-weight:500;color:#5f5f66}
section{margin-bottom:5mm}.step,.shots,.notes,h2{break-inside:avoid}h2{break-after:avoid}
.step{display:grid;grid-template-columns:26px 1fr auto;gap:12px;align-items:start;padding:2.4mm 0;border-top:1px solid #e5e5ea}
.step:first-of-type{border-top:0}
.n{width:26px;height:26px;border-radius:13px;background:#facc15;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:11pt}
.step h3{margin:2px 0 1mm;font-size:11.5pt}
.step p{margin:0;color:#3a3a3c}
.keys{display:flex;gap:6px;align-items:center;padding-top:2px;max-width:62mm;flex-wrap:wrap;justify-content:flex-end}
.key{display:inline-flex;align-items:center;gap:5px;white-space:nowrap;border:1px solid #d1d1d6;background:#f2f2f7;border-radius:9px;padding:5px 9px;font-weight:600;font-size:9.5pt}
.key.pri{background:#facc15;border-color:#facc15}
.g svg{width:15px;height:15px;display:block}
.shots{display:flex;gap:8mm;margin-top:3mm}
figure{margin:0;flex:1;display:flex;flex-direction:column;align-items:center;gap:2mm}
figure img{max-height:44mm;max-width:100%;border-radius:10px;border:1px solid #d1d1d6}
figcaption{font-size:9pt;color:#5f5f66;text-align:center}
.notes{background:#f2f2f7;border-radius:12px;padding:4mm 5mm}
.notes ul{margin:0;padding-left:5mm}.notes li{margin:1mm 0}
"""

def steps(lst):
    return ''.join(f'<div class="step"><span class="n">{i}</span><div><h3>{t}</h3><p>{d}</p></div><div class="keys">{k}</div></div>'
                   for i, (t, d, k) in enumerate(lst, 1))

def page(g):
    shots = ''.join(f'<figure><img src="{img(f)}" alt=""><figcaption>{c}</figcaption></figure>' for f, c in g['shots'])
    return f"""<!DOCTYPE html><html lang="de"><head><meta charset="utf-8"><title>{g['title']}</title><style>{CSS}</style></head><body>
<header><img src="{img('icon-192.png')}" alt=""><div class="brand">Woordjes<span>Vokabeltrainer Niederländisch – Deutsch · {g['device']}</span></div></header>
<h1>{g['title']}</h1><p class="lead">{g['lead']}</p>
<div class="url"><div><small>Diese Adresse in {g['browser']} öffnen</small><br><b>{URL}</b></div></div>
<section><h2>1 · App installieren</h2>{steps(g['install'])}</section>
<section><h2>2 · Neue Vokabeln von der Lehrkraft <small>pro Lektion einmal</small></h2>{steps(g['lists'])}<div class="shots">{shots}</div></section>
<section><h2>3 · So lernst du</h2>{steps(LEARN)}</section>
<section class="notes"><h2>Gut zu wissen</h2><ul>{''.join(f'<li>{n}</li>' for n in g['notes'])}</ul></section>
</body></html>"""

out = REPO / 'docs/anleitung'
with sync_playwright() as p:
    b = p.chromium.launch(args=['--no-sandbox'])
    pg = b.new_page()
    for name, g in GUIDES.items():
        pg.set_content(page(g), wait_until='load')
        pg.pdf(path=str(out / f'woordjes-anleitung-{name}.pdf'), format='A4', print_background=True, prefer_css_page_size=True,
               display_header_footer=True, header_template='<span></span>',
               footer_template='<div style="width:100%;margin:0 16mm;display:flex;justify-content:space-between;font:8pt Fira Sans,sans-serif;color:#5f5f66"><span>© 2026 Ben Müllers · github.com/mllsm66/woordjes-app</span><span>Seite <span class=pageNumber></span> von <span class=totalPages></span></span></div>')
        pg.set_viewport_size({'width': 794, 'height': 1123})
        pg.screenshot(path=f'/tmp/guide-{name}.png', full_page=True)
    print('ok')
