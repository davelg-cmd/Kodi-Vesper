# Abschlussbericht VESPER 2.0.0

Stand: 2026-12-17 · Add-on-ID `skin.vesper` · Version 2.0.0 · xbmc.gui 5.17.0 · Kodi 21 Omega
Übergabeartefakt: `dist/skin.vesper-2.0.0.zip` (genau ein Ordner `skin.vesper/` auf ZIP-Root,
175 Einträge, keine Quellen/Werkzeuge im ZIP).
Branch: `task/vesper-skin-2` (von `task/vesper-skin-1`), `main` aktualisiert; Repository
`github.com/davelg-cmd/Kodi-Vesper`; Commit der 2.0.0-Änderungen: `d6600b2`.

## Ergebnis in drei Kategorien

### A. Umgesetzt und in Kodi 21.3 sichtbar geprüft
- Laden von `skin.vesper 2.0.0` in Kodi 21.3 (Flatpak-Binary, Xvfb 1920×1080, Software-GL) ohne
  Skin-/Include-/Variablen-/Label-Fehler (`skin loaded...`).
- **Netflix-nahes Standardlayout:** Startseite mit Hero-Bereich (Fanart im Hintergrund, Titel,
  Metazeile, Plot, Aktions-Chips „OK – Details öffnen“ / „Wiedergabe im Detail“) und zwei
  horizontalen Querformat-Reihen (16:9) im Profil Leicht; Hero folgt dem fokussierten Titel;
  Fokusrahmen auf der Karte (helle Kontur + innere Akzentlinie + Eckklammern) getrennt von der
  Titelzeile. Belege: `screenshots/kodi21_v2_home_hero_neon_en.png`,
  `screenshots/kodi21_v2_home_rail_neon_en.png`.
- **Futuristisches Neon-Design** mit neu gerenderten SVG-Texturen (Wortzeichen, App-Icon, Splash/
  Startgrafik, Hero-/Fanart-Hintergrund, Fokusrahmen, Platzhalter, Rahmen, Buttons, Dialoge,
  Scrims, Fortschritts-/Scroll-Leisten), Farbstil Neon (Standard) und Graphit (klassisch,
  Gegenprobe mit 3 Poster-Reihen + Bernstein: `screenshots/kodi21_v2_home_kino_graphite_en.png`).
- **Einstellungsseite** (1105) mit neuer Kategorie *Quellen* und allen neuen Optionen gerendert;
  Kategorie-/Gruppenfokus und Radio-Markierung korrekt (`screenshots/kodi21_v2_settings_neon_en.png`).
- **Leicht-Profil belegt:** Beim Start genau 2 Katalogabfragen im Kodi-Log (max. 2 aktive
  Remote-Reihen); Fokuswechsel löst keine neue Abfrage aus; keine Daueranimation.
- In Kodi gefundene und behobene Darstellungsfehler: Fokusrahmen erfasste Titelzeile; fixe
  Menü-/Kategorienliste hielt Fokusdekoration nach Fokuswechsel; `★` fehlte in der eingebetteten
  Schrift.
- **Sandbox-Grenzen (Grundlage der Screenshots):** TMDb Helper konnte in der Sandbox keine echten
  Katalogdaten laden; die neuen Screenshots zeigen unveränderte Skin-Fenster mit lokalen
  Demo-Titeldaten über denselben Plugin-Pfad (Fixture nicht im ZIP). Die Sandbox-Kodi-Version meldete
  `Skin.Set*-Builtins` mit Parametern als Keymapping-Fehler (auch bei 1.0.0 reproduziert); Defaults
  wurden daher für die Tests über `settings.xml` vorgegeben. Details und offene Abnahme in
  `docs/Testbericht.md`.

### B. Umgesetzt und statisch geprüft (Validator: 0 Fehler, 0 Warnungen)
- 88 XML-Dateien wohlgeformt; Manifest 2.0.0, xbmc.gui 5.17.0, 1920×1080 16:9.
- 141 Include-Definitionen, **123 generierte Reihen-Decks** (Seite × Layoutmodus Hero/Reihen ×
  Dichte × Kartenformat × Reihenfolge), 11 Ausdrücke, 281 Strings identisch in DE/EN,
  4.737 Textur-Referenzen, 32 `RowContent_*`-Quellenrouten (nur verifizierte TMDb-Helper-Routen/
  Bibliotheksknoten), ZIP 175 Einträge.
- **Maximale Anpassung:** Farbstile Futuristisch (Neon)/Graphit (Klassisch); 9 Akzente (Cyan,
  Violett, Magenta, Azurblau, Bernstein, Kupfer, Salbei, Eisblau, Lavendel); Layoutmodus
  Hero + Reihen / Nur Reihen; Layout-Presets **Netflix (Standard)**, **Kino**, **Kompakt**,
  **Nur Poster**, **Hero + Poster**; Kartenformat Poster/Querformat; Dichte Kompakt/Normal/Weit;
  Reihenanzahl Automatisch/2/3/4 (im Profil Leicht auf 2 aktive Remote-Reihen begrenzt); Menü und
  Reihen ein-/ausblenden, **umbenennen** (Menü und Reihen), **sortieren** (Menü: Standard/Persönlich
  zuerst; Reihen: Reihenfolge je Seite), **Quelle pro Katalogreihe** (4 verifizierte Routen je
  Reihe), Hintergrundintensität, Animation; getrennte Resets je Bereich und „Alle Einstellungen auf
  Standard“. Einstellungen sind additiv (`vesper_*`) und überleben Updates; neue Defaults sind in
  der Kurzanleitung tabelliert.
- **Detailseite** `DialogVideoInfo` neu: vollflächiges Fanart mit Scrim, Poster, Titel, Metazeile,
  Aktionen (Abspielen, Fortsetzen, Trailer, Staffeln und Episoden, Bewerten, Aktualisieren) und
  Plot-Textbox; alle Kodi-Standard-Control-IDs erhalten.
- **Unverändert aus 1.0.0:** TMDb-Helper- und Trakt-Wege, Region/Anbieter (DE 8/9/337/350),
  Trakt-Erststart-Dialog, persönliche Reihen, lokale Fallback-Reihen, Suche, Menüpunkte,
  Fokuswiederherstellung; Integrationsmatrix fortgeschrieben.
- **Build reproduzierbar:** `python3 build/build.py` führt Generatoren, Textur-Rendering,
  Validierung und ZIP-Paketierung in einem Lauf aus; Ergebnis 0 Fehler/0 Warnungen.

### C. Nicht verifiziert / offen (ehrlich)
- Live-Test der Detailseite mit echten Metadaten, der Katalogreihen mit echten TMDb-Daten, der
  Anbieter-/Suchseiten, des Trakt-Flusses und der Klickwirkung der Einstellungs-Buttons (siehe
  `docs/Testbericht.md` §1, §3, §4).
- Startzeiten, Speicherverbrauch, 720p/4K-Skalierung, TV-Safe-Areas, echte Hardware,
  deutsches UI-Rendering im laufenden Kodi (Strings statisch geprüft).
- Manuelle Abnahmeliste in `docs/Testbericht.md` §5.

## Dateien (Reporoot `~/repos/vesper-skin`)

### Paket und Dokumentation
| Datei | Inhalt |
|---|---|
| `dist/skin.vesper-2.0.0.zip` | Übergabeartefakt, 2.033.948 Bytes, 175 Einträge, nur `skin.vesper/` |
| `README.md` | Projektüberblick, Struktur, Ein-Befehl-Build |
| `docs/Kurzanleitung.md` | Installation, neues Layout, alle Layout-/Farboptionen, Presets, Defaults, Upgrade |
| `docs/Testbericht.md` | Kodi-21.3-Lauf, Sandbox-Grenzen, statische Prüfung, offene Abnahme, Screenshots, Migration |
| `docs/Abschlussbericht.md` | dieses Dokument |
| `docs/Integrationsmatrix.md` | TMDb-Helper-/Trakt-Wege + Quellen pro Reihe (2.0.0) |
| `docs/Lizenzhinweise.md` | Lizenzen unverändert (GPL-2.0-or-later Code, CC BY-SA 4.0 Grafiken, OFL Schrift) |
| `docs/validation-report.json` | Maschinenbericht (0 Fehler, 0 Warnungen) |

### Build-Werkzeuge
| Datei | Änderung in 2.0.0 |
|---|---|
| `build/build.py` | Komplett-Build inkl. XML-Generatoren |
| `build/gen_pages.py` | Layout-Engine: Hero/Reihen, Dichte, Kartenformat, Reihenfolge, Reihenanzahl-Gates, Quellen-Variablen |
| `build/gen_settings.py` | Neue Kategorien/Optionen: Farbstil, 9 Akzente, Layoutmodus, 5 Presets, Reihenanzahl, Quellen, Reihenfolge, Menü-Namen |
| `build/gen_dialogs.py` | Detailseite neu gestaltet, Farbvariablen, Schrift-Glyph-Fix |
| `build/gen_windows.py` | Farbvariablen |
| `build/validate.py` | Prüfung `$EXP`, Quellenrouten, Leicht-Profil-Grenze (≤2 aktive Remote-Reihen je Deck), Deck-Zählung |

### Skin-Quellen (`skin.vesper/`, 175 Dateien im ZIP)
- `addon.xml` (Version 2.0.0, neue Beschreibung), `changelog.txt` (v2.0.0), `LICENSE.txt`
- `xml/`: 88 XML-Dateien, u. a. neu/geändert: `Home.xml`, `Custom_1100…1105` Seiten,
  `Includes.xml` (Hero, Backdrop, Rail, Header, Fokusrahmen, Karten-Reihen, Views),
  `Includes_Rows.xml` (123 Decks), `Includes_Settings.xml`, `Variables.xml` (Farbvariablen,
  Farbstile, Akzente, Menü-Namen, `RowContent_*`/`SourceLabel_*`), `DialogVideoInfo.xml`,
  `DialogSeekBar.xml` u. a. (Farbvariablen), `MyVideoNav.xml`, `Custom_1104/1106`
- `colors/defaults.xml` (Neon-Basis)
- `language/resource.language.de_de/strings.po`, `…en_gb/strings.po` (je 281 Strings; 41 neue IDs
  31384–31426)
- `media/` 77 gerenderte PNG-Texturen (aus `graphics/src/`), `resources/icon.png`, `resources/fanart.jpg`
- `fonts/` Noto Sans (Regular, Medium, SemiBold, Bold) + OFL-Lizenztexte

### SVG-Quellen (`graphics/src/`, 76 Dateien)
- `graphics/src/svg/` (34 Dateien) im neuen Neon-Stil überarbeitet: u. a. `wordmark`, `icon`,
  `splash`, `hero_default`, `fanart_default`, `focus_frame` (weiße Kontur + Eckklammern),
  `focus_inner`, `focus_line`, `poster_frame`, `poster_placeholder`, `landscape_placeholder`,
  `episode_placeholder`, `avatar_placeholder`, `btn_focus`, `btn_nofocus`, `dialog_bg`, `panel_bg`,
  `badge_bg`, `bar_bg`, `bar_fill`, `scroll_bg`, `scroll_bar`, Scrims, Kalibrierhilfen
- `graphics/src/icons/` (42 Dateien): Icon-Familie unverändert (neutrale weiße Strichsymbole)

### Screenshots (`screenshots/`, 6 Dateien)
- Neu (Kodi 21.3, Skin 2.0.0, Demo-Titeldaten, englische UI):
  `kodi21_v2_home_hero_neon_en.png`, `kodi21_v2_home_rail_neon_en.png`,
  `kodi21_v2_settings_neon_en.png`, `kodi21_v2_home_kino_graphite_en.png`
- Aus 1.0.0 (echter Kodi-Lauf, alter Stil): `kodi21_home_trakt_dialog_en.png`,
  `kodi21_home_after_later_en.png`

### Git
- Branch `task/vesper-skin-2` von `task/vesper-skin-1`; Änderungen committet und gepusht,
  `main` auf denselben Stand aktualisiert. `dist/` bleibt per `.gitignore` außerhalb von Git; das
  ZIP wird als Task-Anhang und im Auslöser-DM gemeldet.
