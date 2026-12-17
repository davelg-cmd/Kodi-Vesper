# VESPER – Kodi 21 Omega Skin (`skin.vesper`)

Eigenständiger, fernsehoptimierter Skin für Kodi 21 Omega (Skin-API `xbmc.gui 5.17.0`).
Dieses Repository enthält Skin-Quellcode, eigene SVG-Grafikquellen, Build-/Prüfwerkzeuge, Tests und
Dokumentation.

## Struktur

```
skin.vesper/          Add-on-Quellen (genau dieser Ordner wandert ins ZIP)
  addon.xml, changelog.txt, LICENSE.txt
  xml/                Fenster, Includes, Variablen, Font.xml, Timers.xml (Generator: build/gen_*.py)
  media/              gerenderte Laufzeittexturen (PNG), werden von build/build.py erzeugt
  fonts/              Noto Sans (OFL) + Lizenztexte
  colors/defaults.xml Farbpalette
  language/           strings.po Deutsch (Standard) und Englisch
  resources/          icon.png, fanart.jpg (von build.py erzeugt)
graphics/src/         handgezeichnete SVG-Quellen (icons/ und svg/)
build/
  build.py            reproduzierbarer Build: SVG→PNG, Validierung, ZIP
  validate.py         statischer Validator (XML, Includes, IDs, Ziele, Texturen, Strings, Manifest, ZIP)
  gen_pages.py        erzeugt die Profil-/Dichte-Decks (Home, Filme, Serien, Anbieter, Meine Liste)
  gen_settings.py     erzeugt die Einstellungsseite (1105 + SkinSettings)
  gen_dialogs.py      erzeugt Dialoge und OSD-Fenster
  gen_windows.py      erzeugt Wiedergabe-/System-/Medienfenster
docs/                 Kurzanleitung, Integrationsmatrix, Lizenzhinweise, Testbericht, Abschlussbericht
screenshots/          echte Kodi-21.3-Screenshots (Laufzeitbelege)
dist/                 gebautes skin.vesper-1.0.0.zip
```

## Build

Voraussetzungen: Python 3, `rsvg-convert` (librsvg), Pillow; die Schriftdateien liegen im Repo.

```bash
python3 build/gen_pages.py && python3 build/gen_settings.py \
  && python3 build/gen_dialogs.py && python3 build/gen_windows.py
python3 build/build.py            # Texturen rendern, ZIP bauen, validieren
```

`build/build.py` rendert alle PNGs aus `graphics/src/` (mit der gebündelten Noto-Sans-Schrift für
Textgrafiken über eine temporäre fontconfig-Konfiguration), erzeugt `resources/icon.png` und
`resources/fanart.jpg`, prüft danach alles inklusive ZIP und schreibt `docs/validation-report.json`.

## Dokumentation

- [docs/Kurzanleitung.md](docs/Kurzanleitung.md) – Installation, Abhängigkeiten, Trakt, Profile, Rückkehr zu Estuary
- [docs/Integrationsmatrix.md](docs/Integrationsmatrix.md) – verifizierte TMDb-Helper-/Trakt-Wege
- [docs/Lizenzhinweise.md](docs/Lizenzhinweise.md) – Lizenzen Code/Grafiken/Schrift Dritter
- [docs/Testbericht.md](docs/Testbericht.md) – statisch/in Kodi geprüft/nicht verifiziert + offene Abnahme
- [docs/Abschlussbericht.md](docs/Abschlussbericht.md) – Ergebnis und Dateiliste
