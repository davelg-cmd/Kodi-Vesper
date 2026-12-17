# VESPER – Testbericht

Stand: 2026-12-17 · Testumgebung: Ubuntu 24.04.5-Container (4 vCPU, 8 GB RAM, kein GPU), Bildschirm
1920×1080 über Xvfb + Mesa-lavapipe (Software-GL, `llvmpipe`), Kodi **21.3 Omega** (Flatpak-Binary
`tv.kodi.Kodi` 21.3-Omega, direkt mit der Flatpak-Laufzeit gestartet), Skin `skin.vesper 1.0.0`.

## 1. Was in Kodi 21.3 tatsächlich ablief („Umgesetzt und in Kodi getestet“)

- **Installation/Erkennung:** Kodi listet `skin.vesper v1.0.0` (`CAddonMgr::FindAddons`) und lädt den
  Skin mit `load skin from: …/addons/skin.vesper/ (version: 1.0.0)`, `skin loaded...`. Das Laden
  erfolgt ohne Fehler auf Skin-Ebene; `Timers.xml` wird als gültiger `<timers>`-Root akzeptiert.
- **Startfenster und Startseite:** `Startup.xml` ersetzen auf das Startfenster, `Home.xml` wird als
  `KEEP_IN_MEMORY` geladen; die Startgrafik, die fokussierte Menüleiste (Home mit Bernstein-Icon,
  Fokuslinie, eingeklappte Icon-Leiste) und die Kopfzeile mit Uhrzeit wurden gerendert
  (Screenshot `kodi21_home_trakt_dialog_en.png`).
- **Trakt-Erststart-Dialog:** Der Dialog (ID 1106) erschien beim ersten Start über `Home.xml onload`
  mit beiden Schaltflächen. **„Später“** per Fernbedienung (Rechts, OK) schloss ihn; der Merker
  `vesper_trakt_dismissed=true` wurde in `userdata/addon_data/skin.vesper/settings.xml` gespeichert.
  Beim nächsten Start erschien der Dialog nicht erneut (Screenshot `kodi21_home_after_later_en.png`).
- **TMDb-Helper-fehlen-Zustand:** Ohne installiertes/deaktiviertes TMDb Helper erschien die Karte
  „TMDb Helper ist nicht installiert oder deaktiviert“ mit beiden Aktionen; Navigation/Startseite
  blieben nutzbar (Screenshot).
- **Skin-Standardeinstellungen:** Bei den ersten Starts schrieb Kodi die Standardwerte
  (`vesper_profile=leicht`, `vesper_accent=amber`, `vesper_density=normal`, `vesper_region=DE`,
  `vesper_cardformat=poster`, `vesper_bgintensity=medium`, `vesper_mylist_page=1`) automatisch an.
- **Sprache:** Die Testlaufzeit enthielt nur die englische Sprachressource; die gerenderten Texte
  kamen daher aus `resource.language.en_gb/strings.po` (englische Übersetzung). Die deutsche
  Standardliste (`resource.language.de_de/strings.po`) ist vollständig (gleiche IDs, 240 Strings) und
  wurde statisch geprüft; ein deutscher UI-Screenshot mit Kodi-Sprachpaket `resource.language.de_de`
  steht noch aus (siehe offene Schritte).
- **Ein Fehler wurde in Kodi gefunden und behoben:** Eine Include-Referenz mit XML-Kommentar im
  Include-Text führte zu `Skin has invalid include` (Kodi liest nur den ersten Textknoten). Behoben;
  der Validator prüft das jetzt ausdrücklich.

**Grenze des Laufzeittests:** In derselben Software-GL-Umgebung stellte Kodi nach mehreren
Neustarts die Bildschirmausgabe ein (auch ein frisches Kodi-Profil mit Estuary blieb schwarz/hängen —
also kein Skin-Fehler). Dadurch konnten die Fernbedienungs-, Detail-, Wiedergabe- und
Einstellungs-Szenarien nach dem Einbau von TMDb Helper/Trakt-Modul nicht mehr live durchgespielt
werden. Sie sind unten ehrlich als „nur statisch geprüft“ bzw. „nicht verifiziert“ geführt.

## 2. Automatisierte statische Prüfung (bestanden, 0 Fehler / 0 Warnungen)

Skript `build/validate.py` (läuft in `build/build.py`), Bericht `docs/validation-report.json`:

| Prüfung | Ergebnis |
|---|---|
| XML-Wohlgeformtheit aller 88 Dateien (86 Fenster/Includes, `addon.xml`, `colors/defaults.xml`, `xml/Font.xml`) | bestanden |
| Include-Auflösung rekursiv (46 Include-Definitionen, 129 kontrolliert bedingte Duplikate in exclusiven Profil-/Dichte-Zweigen) | bestanden |
| `$PARAM[...]` nur deklariert/übergeben, $VAR-Referenzen existieren, `$LOCALIZE[>=31000]` in beiden `.po` | bestanden |
| Control-IDs pro (bedingtem) Fensterzweig eindeutig | bestanden |
| Fokus-/Navigationsziele (`onleft/onright/onup/ondown/onpage/pagecontrol/SetFocus`) existieren im expandierten Fenster | bestanden |
| 2.496 Textur-Referenzen (alle statischen Pfade in `media/`) vorhanden; Fallbacks geprüft | bestanden |
| Font-Referenzen in allen Controls existieren in `Font.xml`; Schriftdateien vorhanden | bestanden |
| `ActivateWindow`-Ziele: Custom-Fenster 1100–1106/1105/1106 definiert oder bekannte Kodi-Fensternamen | bestanden |
| Strings: 240 IDs in de_DE und en_GB, ID-Mengen identisch | bestanden |
| Manifest: `skin.vesper`, `xbmc.gui` **5.17.0**, `res 1920×1080 16:9 default`, Assets vorhanden | bestanden |
| ZIP: genau ein Top-Level `skin.vesper/`, 172 Einträge, keine `.svg/.py/.pyc/.md/.zip`, Pflichtdateien vorhanden | bestanden |
| Include-Text auf Kodi-Besonderheiten (kein Kommentar/Whitespace im Namen) | bestanden |

Weitere inhaltliche Prüfungen: alle 7 Menüpunkte, 4 Grafikprofil-/Dichte-Decks je Seite, „Leicht“
instanziiert höchstens 2 Remote-Reihen (max. 2 Deck-Includes je Seite ohne bedingte Zweige — nicht
einfach versteckt, sondern gar nicht erst im XML), TMDb-Helper-Parameter gegen API/Quellcode
(Integrationsmatrix), Provider-IDs DE gegen TMDb.

## 3. Nur statisch geprüft (nicht live in Kodi durchgespielt)

- Fernbedienungs-Navigation der Reihen, Fokus-Wiederherstellung nach Detailseite/Wiedergabe
  (Mechanik: Kodi-Window-Stack plus `Control.Move`-Positionsmerker pro Reihe im XML).
- TMDb-Helper-Reihen (Inhalte über Python-Add-on), Anbieter- und Suche-Seite mit Helper.
- Alle Einstellungsseiten (1105/SkinSettings.xml, Konten, Menü, Reihen, Layout, Presets, Resets) –
  XML/Controls/IDs statisch geprüft, nicht per Fernbedienung durchgeklickt.
- Trakt-Verbindungsfluss (RunScript-Pfad gegen TMDb-Helper-/Modul-Quellcode verifiziert), persönliche
  Reihen, Ab- und Anmeldung, 10-Minuten-Statusaktualisierung.
- Dialoge (Select, Keyboard, Numeric, AddonSettings, Slider, ContextMenu, VolumeBar, SeekBar,
  VideoOSD, VideoInfo) – geladen/eingecheckt im XML-Validator, nicht einzeln aufgerufen.
- „Unsichtbar ≠ ungeladen“-Log-Probe mit TMDb Helper: **nicht** durchgeführt (Helper-Reihen wurden
  in Kodi nicht live geladen); im XML werden Reihen außerhalb des Profilbudgets nicht instanziiert
  (`<include condition=…>` statt `<visible>`), was die Zahl aktiver Remote-Container statisch
  begrenzt (Leicht: 2 Dech-Reihen).

## 4. Nicht verifiziert

- Startzeiten (Kalt/Warm), Speicherverbrauch, Fokusreaktionszeiten, Zahl der Katalogaufrufe je
  Ansicht, Estuary-Vergleich auf demselben Gerät: **nicht gemessen** (Software-GL-Container ist dafür
  nicht aussagekräftig; keine Leistungsbehauptungen).
- Echte Hardware (Android-TV, Raspberry Pi, Fire TV o. ä.), 720p/4K-Skalierung, TV-Safe-Areas auf
  Overscan-Geräten: nur aus 1080p-Layout abgeleitet, nicht auf Gerät geprüft.
- Live-Test von Trakt (Konto, Anmeldung), Live-Test der TMDb-Helper Reihen, Offline-Wechsel mitten im
  Betrieb, Anbieter-/Regionswechsel zur Laufzeit.
- Deutsches UI-Rendering incl. langer Titel (Strings vorhanden, Zweizeilen-Wrap `wrapmultiline` im
  Kartenlayout; optische Prüfung steht aus).

## 5. Offene manuelle Abnahmeschritte (auf echtem Kodi 21.3 mit TV/Fernbedienung)

1. ZIP über „Add-on aus ZIP-Datei installieren“ einspielen, Skin bestätigen, neu starten.
2. Kodi-Sprache auf **Deutsch** stellen (`resource.language.de_de` installieren) und Beschriftungen,
   Umlaute und lange deutsche Titel in Start/Filme/Serien prüfen.
3. TMDb Helper 6.22.9 installieren (Sprache dort auf `de-DE`), Start/Filme/Serien öffnen: Reihen
   laden, „Alle Anzeigen“/Details antippen, Zurück → Position/Fokus der Reihe prüfen.
4. Anbieter-Seite: Anbieterliste öffnen, in „Einstellungen → Einfach → Bevorzugter Anbieter“ Netflix
   wählen, Region DE/AT/CH testen; Reihen „Aktuelle Titel bei …“ und „Leihe & Kauf bei …“ prüfen.
5. Suche: alle drei Einträge, Eingabe über Bildschirmtastatur, getrennte Film-/Serien-Ergebnisse.
6. Trakt: Einrichtung öffnen, anmelden, Status „Verbunden“, Meine Liste (3 Reiter) prüfen, abmelden,
   prüfen, dass persönliche Reihen verschwinden und lokale Reihen bleiben.
7. Offline: WLAN trennen, Kodi neu starten, Offline-Chip und Bedienbarkeit prüfen, Wiederverbindung.
8. Einstellungen: Profile Leicht/Ausgewogen/Kino und Dichte vergleichen, Presets, Resets, Menü/Reihen
   aus-/einblenden, umbenennen; danach Update über bestehende Installation (Settings bleiben).
9. Skalierung 720p/1080p/4K und TV-Safe-Areas auf dem Zielgerät.
10. Leistung: Kalt-/Warmstart und Speicher mit Estuary auf demselben Gerät vergleichen; im Profil
    Leicht im Kodi-Log (`--debug`) prüfen, dass höchstens zwei Remote-Container angefragt werden.

## 6. Screenshots

Die zwei PNGs in `screenshots/` sind echte Kodi-21.3-Ausgaben aus dieser Laufzeit (deutsche Sicht
auf Englisch, da nur en_gb-Sprachressource installiert; TMDb Helper im Zustand „nicht installiert“):

- `kodi21_home_trakt_dialog_en.png` – Startseite mit eingeklappter/aufgeklappter Icon-Leiste und
  Trakt-Erststart-Dialog.
- `kodi21_home_after_later_en.png` – nach „Später“: Startseite mit Fehlend-Karte für TMDb Helper.

## 7. Migration / Updates

Die Skin-Einstellungen liegen in `userdata/addon_data/skin.vesper/settings.xml`. Alle Schlüssel sind
additiv (`vesper_*`); leere/fehlende Werte werden in `Variables.xml`/`Home.xml onload` auf Standard
abgebildet (z. B. `vesper_profile` leer ≡ `leicht`). Es werden keine Schlüssel umbenannt oder
gelöscht, daher ist für 1.0.0 keine Migration nötig; bei künftigen Umbenennungen ist ein idempotenter
`onload`-Migrator (alt → neu, nur wenn neu leer) vorgesehen. Upgrades des Skins (neue Version, gleiche
Add-on-ID) lassen `settings.xml` unangetastet – vorbezeichnete Einstellungen bleiben erhalten.
