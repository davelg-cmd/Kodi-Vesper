# Lizenzhinweise VESPER (skin.vesper) 2.0.0

Stand: 2026-12-17 (Version 2.0.0; Lizenzen unverändert gegenüber 1.0.0)

## 1. Skin-Quellcode (XML, Build-Skripte, Validator)

Lizenz: **GNU General Public License v2.0 oder später (GPL-2.0-or-later)**.
Die vollständige Lizenz liegt als `LICENSE.txt` im Skin-Ordner (und unter `skin.vesper/LICENSE.txt`
im Repository). Die Skins von Kodi stehen üblicherweise unter GPL-2.0-or-later; VESPER enthält keinen
fremden Skin-Code und keine Übernahmen aus Estuary, Bingie oder Arctic Zephyr – Estuary diente
ausschließlich als Nachschlagewerk für die von Kodi 21 geforderten Fenster-/Control-Verträge. Bei den
Include-Dateien von Estuary schaut nur der Build-Validator nach; kopiert wurde nichts.

## 2. Eigene Grafiken (SVG-Quellen unter `graphics/src/`)

Lizenz: **Creative Commons Namensnennung – Weitergabe unter gleichen Bedingungen 4.0
International (CC BY-SA 4.0)**, https://creativecommons.org/licenses/by-sa/4.0/legalcode
Urheber: VESPER-Projekt.

Eigenständig gezeichnete SVG-Quellen und daraus per `build/build.py` gerenderte Texturen (in 2.0.0
im futuristischen Neon-Stil überarbeitet; Wortzeichen, App-Icon, Splash/Startgrafik, Hero-/Fanart-
Hintergrund, Fokusrahmen mit Eckklammern, Platzhalter, Rahmen, Buttons, Dialog-/Panel-Flächen,
Scrims, Fortschritts- und Scroll-Leisten, Badges):
- Wortzeichen (`wordmark.svg`), App-/Add-on-Icon (`icon.svg`), Start-/Hintergrundgrafik
  (`hero_default.svg`, `splash.svg`, `fanart_default.svg`), Scrims (`scrim_left.svg`, `scrim_bottom.svg`),
  Panel-/Dialoghintergründe (`dialog_bg.svg`, `panel_bg.svg`, `btn_focus.svg`, `btn_nofocus.svg`,
  `poster_frame.svg`, `poster_frame_focus.svg`, `focus_frame.svg`, `focus_inner.svg`, `focus_line.svg`,
  `focus_underline.svg`, `tick.svg`, `badge_bg.svg`, `bar_bg.svg`, `bar_fill.svg`, `scroll_bg.svg`,
  `scroll_bar.svg`, `white.svg`), Kalibrierhilfen (`cal_tl.svg`, `cal_br.svg`, `cal_ratio.svg`,
  `cal_sub.svg`, `cal_reset.svg`), Platzhalter (`poster_placeholder.svg`, `landscape_placeholder.svg`,
  `episode_placeholder.svg`, `fanart_default.svg`, `avatar_placeholder.svg`).
- Icon-Familie (`graphics/src/icons/`): 42 eigene Strichsymbole (Navigation, Wiedergabe, Suche, Favoriten,
  Einstellungen, Untertitel, Audio, Konto, Fortschritt, Fehler, Offline, Radio-Zustände u. a.).
Keine Marken, Logos oder Icons Dritter wurden nachgezeichnet oder übernommen.

## 3. Schriften

**Noto Sans** (Regular, Medium, SemiBold, Bold) von Google LLC / Noto Project Authors.
Lizenz: **SIL Open Font License 1.1 (OFL-1.1)** – Lizenztext liegt bei:
`skin.vesper/fonts/OFL.txt` sowie `skin.vesper/fonts/OFL-Noto.txt`.
Bezug: https://github.com/notofonts/noto-fonts (hinted/ttf/NotoSans). Die Schriftdateien sind im ZIP
enthalten und werden zusätzlich für die per rsvg-kanone gerenderten Textgrafiken verwendet
(Build-Werkzeug, nicht Teil des ZIPs).

## 4. Laufzeitanforderungen Kodi

Kodi ist GPL-2.0-or-later. Die von Kodi bereitgestellten Elemente (`xbmc.gui 5.17.0`, Built-ins,
Fenster-/Control-IDs, Info-Labels, Standard-Bibliotheksknoten) werden über die offizielle Skin-API
seiner Lizenz gemäß verwendet.

## 5. Optionale Add-ons (nicht mitgeliefert, nicht gebündelt)

- **TheMovieDb Helper** (`plugin.video.themoviedb.helper`, GPL-3.0-or-later, jurialmunkey) –
  hinzugefügt vom Nutzer über die Kodi-Installationskarte; VESPER bettet keinen Code daraus ein und
  liefert keine Zugangsdaten.
- **Trakt-Sync-Modul** (`script.module.tmdbhelper.sync.trakt`, GPL-3.0-or-later, jurialmunkey) – Token
  und Anmeldung verbleiben im Modul.
- **TMDb-Daten** (TMDb API) und Anbieterzuordnung (JustWatch): Datenquelle der Reihen, keine
  Bestandteile des Skins; Namensnennung erscheint in TMDb Helpers Hinweisen. Es sind keine
  Drittanbieter-Repository-Adressen im Skin hinterlegt und nichts wird automatisch installiert.

## 6. Keine Drittmaterialien

Es sind **keine** Sounds, Poster, Fanarts, Anbieterlogos, Icons oder Schriftsätze Dritter im ZIP
außer den unter 3 genannten Noto-Sans-Dateien und unserem eigenen Code/Grafiken. Medienposter und
Fanart kommen zur Laufzeit aus der Datenquelle (TMDb/TMDb Helper) und sind nie Teil des Skins.
