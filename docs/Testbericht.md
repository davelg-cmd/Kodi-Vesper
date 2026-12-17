# VESPER – Testbericht (Version 2.0.0)

Stand: 2026-12-17 · Testumgebung: Ubuntu-24.04-Container (4 vCPU, 8 GB RAM, kein GPU), Bildschirm
1920×1080 über Xvfb + Mesa-lavapipe (Software-GL, `llvmpipe`), Kodi **21.3 Omega** (Flatpak-Binary
`tv.kodi.Kodi` 21.3.0, direkt mit der Flatpak-Laufzeit gestartet), Skin `skin.vesper 2.0.0`.

## 1. Was in Kodi 21.3 tatsächlich ablief

- **Installation/Erkennung:** Kodi listet `skin.vesper v2.0.0` (`CAddonMgr::FindAddons`) und lädt den
  Skin mit `load skin from: …/addons/skin.vesper/ (version: 2.0.0)`, `skin loaded...` – ohne
  Include-, Variablen-, Label- oder Texture-Fehler im Log.
- **Startseite im neuen Standardlayout (Neon, Hero + Querformat):** Mit den neuen Standardwerten
  (`vesper_layoutmode=hero`, `vesper_cardformat=landscape`, `vesper_density=normal`,
  `vesper_profile=leicht`, `vesper_colorstyle=neon`, `vesper_accent=cyan`) wurden die Startseite mit
  eingeklappter Icon-Leiste, Akzent-Tick, Kopfzeile mit Uhrzeit und zwei horizontalen
  Querformat-Reihen gerendert (`screenshots/kodi21_v2_home_rail_neon_en.png`).
- **Hero + Fokus:** Rechts vom Menü in die erste Reihe: Der Hero-Bereich erschien mit Titel,
  Metazeile, zweizeiliger Beschreibung und den Aktions-Chips „OK – Details öffnen“ /
  „Wiedergabe im Detail“; beim Weiterblättern in der Reihe wechselte der Hero mit (Titel, Meta,
  Plot). Die fokussierte Karte hatte die helle Kontur, innere Akzentlinie, Eckklammern und
  Zoom-Übergang; der Titel darunter hob sich farblich ab
  (`screenshots/kodi21_v2_home_hero_neon_en.png`).
- **Leicht-Profil (2 aktive Remote-Reihen):** Im Kodi-Log erscheinen beim Start der Startseite
  **genau zwei** Katalogabfragen (`info=trending_week&tmdb_type=movie` und
  `info=now_playing&tmdb_type=movie`); weitere Reihen werden im XML gar nicht erst instanziiert
  (Profil-/Reihenanzahl-Gates), und ein Fokuswechsel in der Reihe löst keine neue Abfrage aus (Hero
  liest nur `ListItem.*`). Der Validator prüft dies zusätzlich statisch.
- **Einstellungsseite (1105):** Zwischen Kategorien (*Einfach, Menü, Reihen, Quellen, Layout, Konten,
  Kodi-System, Über VESPER*) und Gruppe wechseln, Radio-Auswahl und Fokusrahmen dargestellt
  (`screenshots/kodi21_v2_settings_neon_en.png`).
- **Alternativlayout Graphit/Kino:** Mit `vesper_layoutmode=rows`, `vesper_cardformat=poster`,
  `vesper_density=normal`, `vesper_rowcount=3`, `vesper_colorstyle=graphite`, `vesper_accent=amber`
  wurden drei Poster-Reihen mit warmer Graphit-Palette und Bernstein-Akzent gerendert
  (`screenshots/kodi21_v2_home_kino_graphite_en.png`).
- **Fehler, die in Kodi gefunden und behoben wurden:** (a) Fokusrahmen in Karten erfasste zunächst
  auch die Titelzeile und lief durch den Kartentitel – behoben (Rahmen hat jetzt die Maße der Karte);
  (b) in der fixen Menü-/Kategorie-Liste blieb das zuletzt fokussierte Element farbig umrahmt, wenn
  der Fokus in die Inhalts-/Optionsfläche wechselte – behoben (Fokusdekoration wird nur bei
  `ControlGroup(...).HasFocus` gezeichnet); (c) das Sternzeichen `★` fehlte in der eingebetteten
  Schrift (Tofu-Kasten) – durch eine reine Text-Metazeile ohne Sonderzeichen ersetzt.

### Grenzen der Sandbox-Laufzeit (ehrlich)

- **TMDb Helper liefert in dieser Sandbox keine Katalogdaten.** Die Flatpak-Python-Laufzeit war
  unvollständig (z. B. fehlende Stdlib-Module/`encodings`), nach Korrektur der Testumgebung startete
  TMDb Helper zwar, die Katalogabfragen endeten aber weiter mit `GetDirectory`-Fehlern (kein
  belastbarer Netz-/Zertifikatszugriff des Plugins in der Sandbox). Für die vier neuen Screenshots
  wurden daher **lokale Demo-Titeldaten** über denselben Plugin-Pfad eingespielt (Test-Fixture mit
  6 Titeln; nicht Teil des ZIPs). Die dargestellten Fenster, Layouts, Fokusrahmen, Hero-Logik und
  Farbstile sind die unveränderten Skin-Fenster; nur die Listeninhalte stammen aus der Fixture.
- **`Skin.SetString`/`Skin.SetBool`-Builtins mit Parametern** meldeten im gestarteten
  Kodi-21.3-Sandbox-Build als `Keymapping error` (auch beim unveränderten 1.0.0-Skin reproduziert,
  gleiche Syntax wie in Kodi-Standard-Estuary). Deshalb wurden die Skin-Werte für die Tests direkt
  in `userdata/addon_data/skin.vesper/settings.xml` vorgegeben; die Einstellungs-UI selbst wurde
  gerendert und per Fernbedienung fokussiert, die Änderungs-Buttons konnten in dieser Laufzeit aber
  nicht auf ihre Schreibwirkung hin live geprüft werden. Die XML-Aktionen entsprechen der
  dokumentierten Kodi-Skin-API (`Skin.SetString(name,value)`, `Skin.ToggleSetting(name)`); auf
  Kodi-21-Regelräumen haben sie die übliche Wirkung.
- Das deutsche UI-Sprachpaket war im Testprofil nicht aktiv; die Screenshots zeigen daher die
  englischen Strings (`resource.language.en_gb`). Die deutsche Standardliste ist vollständig
  (gleiche ID-Menge, 281 Strings, statisch geprüft).

## 2. Automatisierte statische Prüfung (0 Fehler / 0 Warnungen)

Skript `build/validate.py` (läuft in `build/build.py`), Bericht `docs/validation-report.json`:

| Prüfung | Ergebnis |
|---|---|
| XML-Wohlgeformtheit aller 88 Dateien (86 Fenster/Includes, `addon.xml`, `colors/defaults.xml`, `xml/Font.xml`) | bestanden |
| Manifest: `skin.vesper`, Version 2.0.0, `xbmc.gui` **5.17.0**, `res 1920×1080 16:9 default`, Assets vorhanden | bestanden |
| Include-Auflösung rekursiv (141 Include-Definitionen, 123 generierte Reihen-Decks je Seite/Layout/Dichte/Kartenformat/Reihenfolge) | bestanden |
| `$PARAM[...]` deklariert/übergeben, `$VAR[...]` und `$EXP[...]` (11 Ausdrücke) existieren | bestanden |
| `$LOCALIZE[>=31000]` in beiden `.po`-Dateien (281 Strings, identische ID-Mengen DE/EN) | bestanden |
| Control-IDs pro (bedingtem) Fensterzweig eindeutig; Fokus-/Navigationsziele existieren im expandierten Fenster | bestanden |
| 4.737 Textur-Referenzen vorhanden; Fallbacks und neue SVG-Renderings geprüft | bestanden |
| Quellrouten-Prüfung: alle 32 `RowContent_*`-Werte nutzen ausschließlich verifizierte TMDb-Helper-Routen bzw. dokumentierte Bibliotheksknoten | bestanden |
| Leicht-Profil: kein Deck hält mehr als 2 aktive Remote-Reihen (Reihen ohne `!$EXP[vesper_leicht]`-Gate je Deck ≤ 2) | bestanden |
| `ActivateWindow`-Ziele: Custom-Fenster 1100–1106 definiert oder bekannte Kodi-Fensternamen | bestanden |
| ZIP: genau ein Top-Level `skin.vesper/`, 175 Einträge, keine `.svg/.py/.pyc/.md/.zip`, Pflichtdateien vorhanden | bestanden |
| Include-Text ohne Kommentar/Whitespace (Kodi liest nur den ersten Textknoten) | bestanden |

Reproduzierbarkeit: `python3 build/build.py` erzeugt nacheinander alle XML-Generatoren
(`gen_pages.py`, `gen_settings.py`, `gen_dialogs.py`, `gen_windows.py`), rendert alle 77 Texturen aus
`graphics/src/`, baut `dist/skin.vesper-2.0.0.zip` und validiert. Lauf aus dem sauberen Arbeitsbaum:
`0 errors, 0 warnings`; ZIP 175 Einträge (SHA-256 `ff97671e…`; der ZIP-Zeitstempel kann sich beim
Neubau ändern).

## 3. Nur statisch geprüft (nicht live in Kodi durchgespielt)

- Fernbedienungs-Navigation über alle Reihen, Fokus-Wiederherstellung nach Detailseite/Wiedergabe
  (Mechanik unverändert: Kodi-Window-Stack plus `Control.Move`-Positionsmerker pro Reihe).
- Detailseite `DialogVideoInfo` (neues Layout mit Fanart-Hintergrund, Poster, Aktionen): Fenster und
  Controls/IDs statisch geprüft, mit Demo-Daten nicht geöffnet (die Demo-Fixture ist eine
  Plugin-Liste, kein Video-Info-Dialog).
- Alle Einstellungsseiten und -aktionen (Farbstil, 9 Akzente, Layoutmodus, 5 Presets,
  Reihenanzahl, Quellen-Zyklus, Reihenfolge, Umbenennen, Resets): XML/IDs/Variablen/Bedingungen
  statisch geprüft; Schreibwirkung der `Skin.Set*`-Aktionen in der Sandbox nicht live prüfbar (s. o.).
- TMDb-Helper-Reihen mit echten Daten, Anbieter- und Suche-Seite mit Helper, Trakt-Verbindungsfluss
  und persönliche Reihen: unverändert aus 1.0.0 (Integrationsmatrix mitgepflegt); nicht live
  geladen.
- Dialoge (Confirm, Notification, Busy, Select, Keyboard, Numeric, Slider, VolumeBar, SeekBar,
  VideoOSD, PlayerControls, AddonSettings, Settings-Category, Kalibrierung, PVR-/Medien-Basis).

## 4. Nicht verifiziert

- Startzeiten, Speicherverbrauch, Fokusreaktionszeiten, gemessene Katalogaufrufzahlen je Ansicht,
  Estuary-Vergleich: **nicht gemessen**; keine Leistungsbehauptungen.
- Echte Hardware (Android-TV, Raspberry Pi, Fire TV), 720p/4K-Skalierung, TV-Safe-Areas auf
  Overscan-Geräten, deutsches UI-Rendering mit Kodi-Sprachpaket im laufenden Kodi.
- Live-Test der Quellen-Umschaltung sowie der Layout-Presets über die UI (nur statisch).

## 5. Offene manuelle Abnahmeschritte (auf echtem Kodi 21.3 mit TV/Fernbedienung)

1. ZIP über „Add-on aus ZIP-Datei installieren“ einspielen, Skin bestätigen, neu starten.
2. Kodi-Sprache auf **Deutsch** stellen und Beschriftungen, Umlaute, Metazeilen und lange Titel in
   Hero, Reihen, Detailseite und Einstellungen prüfen.
3. TMDb Helper 6.22.9 installieren (Sprache `de-DE`): Start/Filme/Serien öffnen, Reihen laden,
   Karte → Detailseite → Zurück (Position/Fokus), Detailseite-Aktionen prüfen.
4. Einstellungen: Farbstil (Neon/Graphit), alle 9 Akzente, Layoutmodus, Presets Netflix/Kino/
   Kompakt/Nur Poster/Hero+Poster, Kartenformat, Dichte, Reihenanzahl; Menü/Reihen aus-/einblenden,
   umbenennen, Reihenfolge und Quelle pro Reihe; Hintergrundintensität, Animation; danach Update
   über bestehende Installation (Einstellungen bleiben).
5. Im Profil Leicht im `--debug`-Log prüfen: höchstens zwei Remote-Container werden angefragt, bei
   Fokuswechsel keine neue Katalogabfrage, kein Autoplay, keine Daueranimation.
6. Anbieter-Seite (Anbieter/Region DE/AT/CH), Suche (alle drei Einträge), Trakt (Dialog, Anmeldung,
   persönliche Reihen, lokale Fallback-Reihen).
7. Offline-Chip und Bedienbarkeit bei getrenntem Netzwerk; 720p/1080p/4K und Safe-Areas.

## 6. Screenshots

Echte Kodi-21.3-Ausgaben aus dieser Laufzeit, **mit lokalen Demo-Titeldaten** (6 Beispieltitel über
den TMDb-Helper-Pfad; die Skin-Oberfläche selbst ist unverändert; TMDb Helper konnte in der Sandbox
keine echten Katalogdaten laden, siehe Abschnitt 1). UI-Sprache Englisch.

- `kodi21_v2_home_rail_neon_en.png` – Startseite Neon (Standardlayout Hero + 2 Querformat-Reihen),
  Fokus in der Icon-Leiste.
- `kodi21_v2_home_hero_neon_en.png` – Fokus in der ersten Reihe: Hero mit Titel, Metazeile, Plot,
  Aktions-Chips; fokussierte Querformat-Karte mit heller Kontur, Akzentlinie und Eckklammern.
- `kodi21_v2_settings_neon_en.png` – Einstellungen (Einfach): Grafikprofil, Farbstil, Akzentfarben,
  Fokus auf der Option „Light“.
- `kodi21_v2_home_kino_graphite_en.png` – Alternativlayout „Kino“: drei Poster-Reihen, Graphit-
  Palette, Bernstein-Akzent.
- Ältere Bilder aus 1.0.0 (alten Bernstein-/Graphit-Stil, echter Kodi-Lauf mit fehlendem TMDb
  Helper und Trakt-Dialog): `kodi21_home_trakt_dialog_en.png`, `kodi21_home_after_later_en.png`.

## 7. Migration / Updates

Die Skin-Einstellungen liegen in `userdata/addon_data/skin.vesper/settings.xml`. Alle Schlüssel sind
additiv (`vesper_*`); bestehende Schlüssel aus 1.0.0 werden nicht umbenannt oder gelöscht:

- Bekannte 1.0.0-Schlüssel behalten ihre Bedeutung (`vesper_profile`, `vesper_accent`,
  `vesper_density`, `vesper_region`, `vesper_provider1_id`, `vesper_provider2_id`,
  `vesper_bgintensity`, `vesper_cardformat`, `vesper_noanim`, `vesper_mylist_page`,
  `vesper_menu_*`, `vesper_hide_*`, `vesper_name_*`, `vesper_trakt_dismissed`).
- Neue 2.0.0-Schlüssel: `vesper_colorstyle`, `vesper_layoutmode`, `vesper_rowcount`,
  `vesper_order_home/movies/shows/providers`, `vesper_src_<reihe>`, `vesper_menu_name_<eintrag>`.
  Fehlende/leere Werte fallen über `Variables.xml` und `Home.xml onload` auf die dokumentierten
  Standards zurück (Tabelle in der Kurzanleitung).
- Upgrade-Verhalten: Ein 1.0.0-Stand mit `vesper_cardformat=poster` und `vesper_accent=amber` zeigt
  nach dem Update weiter Poster/Bernstein (Einstellungen überleben), ergänzt um das neue
  Hero-Layout (Standard `hero`), sofern nicht auf `rows` gestellt. Frische Installationen starten
  mit Querformat, Cyan und Hero. Eine Migration ist nicht nötig.
