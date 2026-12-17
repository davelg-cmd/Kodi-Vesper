# VESPER 2.0 – Kodi 21 Omega Skin (`skin.vesper`)

Eigenständiger, fernsehoptimierter Skin für Kodi 21 Omega (Skin-API `xbmc.gui 5.17.0`).
Version 2.0 bringt ein **Netflix-nahes Standardlayout** (großer Hero-Bereich mit Fanart, Titel,
Metazeile, Plot und Aktions-Chips; horizontale 16:9-Reihen), ein **futuristisches Neon-Design**
(dunkle Flächen, kühle Leucht-Akzente, scharfe Linien, fokussichere Kontur mit Eckklammern) und
**maximale Anpassung** (Farbstile Neon/Graphit, 9 Akzente, Layout-Presets Netflix/Kino/Kompakt/
Nur Poster/Hero + Poster, Kartenformat, Dichte, Reihenanzahl, Menü/Reihen ein-/ausblenden,
umbenennen, sortieren, Quelle pro Reihe, Hintergrundintensität, Animation).

Dieses Repository enthält Skin-Quellcode, eigene SVG-Grafikquellen, Build-/Prüfwerkzeuge, Tests und
Dokumentation.

## Struktur

```
skin.vesper/          Add-on-Quellen (genau dieser Ordner wandert ins ZIP)
  addon.xml, changelog.txt, LICENSE.txt
  xml/                Fenster, Includes, Variablen, Font.xml, Timers.xml (Generatoren: build/gen_*.py)
  media/              gerenderte Laufzeittexturen (PNG), werden von build/build.py erzeugt
  fonts/              Noto Sans (OFL) + Lizenztexte
  colors/defaults.xml Farbpalette (Neon-Basis)
  language/           strings.po Deutsch (Standard) und Englisch
  resources/          icon.png, fanart.jpg (von build.py erzeugt)
graphics/src/         handgezeichnete SVG-Quellen (icons/ und svg/)
build/
  build.py            reproduzierbarer Komplett-Build: XML-Generatoren, SVG→PNG, Validierung, ZIP
  validate.py         statischer Validator (XML, Includes/IDs, Variablen/Ausdrücke, Quellenrouten,
                      Leicht-Profil-Grenze, Texturen, Strings, Manifest, ZIP)
  gen_pages.py        erzeugt die Layout-/Dichte-/Kartenformat-/Reihenfolge-Decks und Seiten
  gen_settings.py     erzeugt die Einstellungsseite (1105 + SkinSettings)
  gen_dialogs.py      erzeugt Dialoge und OSD-Fenster (inkl. neu gestalteter Detailseite)
  gen_windows.py      erzeugt Wiedergabe-/System-/Medienfenster
docs/                 Kurzanleitung, Integrationsmatrix, Lizenzhinweise, Testbericht, Abschlussbericht
screenshots/          echte Kodi-21.3-Screenshots (2.0 mit Demo-Titeldaten, dazu 1.0-Historienbilder)
dist/                 gebautes skin.vesper-2.0.0.zip (nicht in Git, per .gitignore)
```

## Build

Voraussetzungen: Python 3, `rsvg-convert` (librsvg), Pillow; die Schriftdateien liegen im Repo.

```bash
python3 build/build.py            # Generatoren + Texturen + ZIP + Validierung
```

`build/build.py` ruft die vier XML-Generatoren auf, rendert alle 77 PNG-Texturen aus
`graphics/src/` (mit der gebündelten Noto-Sans-Schrift für Textgrafiken über eine temporäre
fontconfig-Konfiguration), erzeugt `resources/icon.png` und `resources/fanart.jpg`, baut
`dist/skin.vesper-2.0.0.zip` (genau ein Ordner `skin.vesper/`) und prüft danach alles inklusive ZIP;
der Bericht landet in `docs/validation-report.json`. Einzelschalter: `--no-gen`, `--no-textures`,
`--no-validate`, `--no-package`.

## Dokumentation

- [docs/Kurzanleitung.md](docs/Kurzanleitung.md) – Installation, Standardlayout, neue Layout- und Farboptionen, Presets, Standardwerte, Upgrade
- [docs/Integrationsmatrix.md](docs/Integrationsmatrix.md) – verifizierte TMDb-Helper-/Trakt-Wege inkl. Quellen pro Reihe
- [docs/Lizenzhinweise.md](docs/Lizenzhinweise.md) – Lizenzen Code/Grafiken/Schrift Dritter (unverändert)
- [docs/Testbericht.md](docs/Testbericht.md) – statisch/in Kodi 21.3 geprüft/nicht verifiziert, Sandbox-Grenzen, offene Abnahme
- [docs/Abschlussbericht.md](docs/Abschlussbericht.md) – Ergebnis und Dateiliste (2.0.0)
