# VESPER 2.0 – Kurzanleitung (Deutsch)

VESPER ist ein eigenständiger, für Fernbedienung gebauter Skin für **Kodi 21 Omega** (xbmc.gui 5.17.0).
Design in Version 2.0: dunkle, tiefe Flächen, kühle Neon-/Leucht-Akzente (Standard **Cyan**),
scharfe Linien, dezente Leuchtkanten und eine helle Fokus-Kontur mit Eckklammern, die auch ohne
Farbwahrnehmung erkennbar bleibt. Standardlayout ist ein **Netflix-nahes Layout** mit großem
Hero-Bereich oben und horizontalen Reihen mit Querformat-Karten (16:9) darunter.

## 1. Installation

1. `skin.vesper-2.0.0.zip` herunterladen.
2. In Kodi: **Einstellungen → Add-ons → Add-on aus ZIP-Datei installieren** → ZIP wählen.
3. Nach der Installation fragt Kodi, ob der Skin verwendet werden soll → **Ja**.
4. Alternativ: **System → Einstellungen → Oberfläche → Skin → Skin** → *VESPER* wählen.
5. Kodi ggf. neu starten, damit Sprache und Schriften vollständig geladen werden.

Der Skin enthält genau einen Ordner `skin.vesper` auf ZIP-Ebene und ausschließlich Laufzeitdateien
(XML, PNG-Texturen, Schriften, Sprachdateien, Lizenztexte). Quellen und Build-Werkzeuge liegen im
Quellcode-Repository, nicht im ZIP.

**Rückkehr zu Estuary:** Einstellungen → Oberfläche → Skin → Skin → *Estuary* wählen (Estuary ist
in Kodi 21 eingebaut und kann nicht deinstalliert werden). Der VESPER-Skin kann danach unter
Einstellungen → Add-ons → Meine Add-ons → Benutzeroberflächen-Skins entfernt werden; seine
Einstellungen liegen in `userdata/addon_data/skin.vesper/settings.xml`.

## 2. Abhängigkeiten

- **Pflicht:** Kodi 21.x (getestet statisch gegen Kodi 21.3 Omega, xbmc.gui 5.17.0; Laufzeittests siehe
  Testbericht).
- **Optional für Katalogreihen:** TheMovieDb Helper (`plugin.video.themoviedb.helper`), verifizierte
  Version **6.22.9** (Quellcode geprüft). Fehlt oder deaktiviert das Add-on, zeigt VESPER eine
  verständliche Karte mit „Add-on installieren“ und „Zu Einstellungen“; Bibliothek, Einstellungen und
  Navigation bleiben bedienbar.
- **Optional für persönliche Reihen:** Trakt über das TMDb-Helper-Sync-Modul
  (`script.module.tmdbhelper.sync.trakt`, getestet gegen Quellcode v1.3.8). Die Anmeldung läuft
  ausschließlich dort; VESPER speichert keine Zugangsdaten und enthält keine Schlüssel.
- Es werden **keine** Drittanbieter-Repositories vorausgesetzt oder automatisch aktiviert. TMDb Helper
  und das Trakt-Modul werden nur über den normalen Kodi-Weg (Installieren-Karte / Add-on-Installation)
  ergänzt, wenn du das willst.

Alle Wege, Parameter und Provider-IDs sind unverändert aus 1.0.0 übernommen und in der
[Integrationsmatrix](Integrationsmatrix.md) dokumentiert.

## 3. Das neue Standardlayout (Netflix-nah)

- **Hero-Bereich oben** (Start, Filme, Serien, Anbieter): großes Fanart im Hintergrund, darüber
  Titel, Metazeile (Jahr · Genre · Bewertung · Dauer), zweizeilige Beschreibung und klare
  Aktions-Chips („OK – Details öffnen“, „Wiedergabe im Detail“, bei Fortschritt zusätzlich der
  Fortschrittsbalken). Der Hero spiegelt den gerade fokussierten Titel der Reihe darunter; er löst
  keine eigene Katalogabfrage aus.
- **Horizontale Reihen mit Querformat-Karten (16:9)** unterhalb des Hero, standardmäßig zwei Reihen
  im Profil Leicht. Reihentitel mit Akzent-Kennstrich, klare Kartenbeschriftung unter der Karte,
  Fortschrittsbalken bei „Weiter ansehen“.
- **Detailseite** (`DialogVideoInfo`): großflächiges Fanart mit Scrim, Poster links, Titel,
  Metazeile, Aktionen (Abspielen, Fortsetzen, Trailer, Staffeln und Episoden, Bewerten,
  Aktualisieren) und Beschreibungstextbox.
- **Ruhige Bedienung:** Links am Reihenanfang zurück ins Menü, oben/unten wechselt die Reihe,
  links/rechts den Titel; die horizontale Position jeder Reihe wird gemerkt, Zurück von Detail/
  Wiedergabe stellt Reihe und Fokus wieder her. Karten öffnen die Detailansicht, nicht sofort die
  Wiedergabe. Leere Reihen zeigen ihren Zustand („Keine Titel gefunden“) und lassen sich immer über
  links/oben/unten verlassen – keine Fokusfallen.
- **Menüpunkte unverändert:** Start, Filme, Serien, Anbieter, Suche, Meine Liste, Einstellungen.
  Menü und Reihen lassen sich ein-/ausblenden, umbenennen und sortieren (siehe Abschnitt 6).

## 4. Navigation per Fernbedienung

- Linke Leiste: schmal (nur Icons). Hat sie Fokus, klappt sie mit weißer Kontur, Eckklammern,
  Akzentlinie und Beschriftungen auf. Die Inhaltsfläche beginnt fest bei 360 px und springt nicht.
- Rechts vom Menü springt in die erste Inhaltsreihe; links am Reihenanfang zurück ins Menü;
  oben/unten wechselt die Reihe. Karten öffnen die Detailansicht (TMDb Helper), Wiedergabe erst dort.
- Zurück von Detail oder Wiedergabe kehrt zur vorherigen Position zurück (Kodi-Window-Stack; jede
  Reihe merkt sich zusätzlich ihre eigene horizontale Position).
- Reihen werden nur im aktiven Layout-/Dichte-/Kartenformat-Zweig aufgebaut; leere oder ausgeblendete
  Reihen erzeugen keine Fokusfallen.

## 5. Suche

**Suche** trennt Film und Serie: drei Schaltflächen *Filme durchsuchen*, *Serien durchsuchen*,
*Filme und Serien durchsuchen*. TMDb Helper öffnet dafür seine eigene Suchabfrage (Bildschirmtastatur
des Skins); Ergebnisse erscheinen in der Video-Ansicht.

## 6. Anpassung (maximal)

Alle Optionen liegen unter **Einstellungen** (Menüpunkt ganz unten) in den Kategorien
*Einfach, Menü, Reihen, Quellen, Layout, Konten, Kodi-System, Über VESPER*.

### Einfach
- **Grafikprofil:** *Leicht* (Standard; **maximal zwei aktive Remote-Reihen pro Ansicht**, keine
  Katalogabfragen bei Fokuswechsel, kein Autoplay, keine Daueranimation), *Ausgewogen* (kurze
  Übergänge, verzögertes Fanart), *Kino* (reichhaltiger, weiterhin ohne Autoplay).
- **Farbstil:** *Futuristisch (Neon)* (Standard: tiefe blau-schwarze Flächen, kühles Weiß) oder
  *Graphit (Klassisch)* (warme Graphit-Töne wie in 1.0).
- **Akzentfarbe (9):** Cyan (Standard), Violett, Magenta, Azurblau, Bernstein, Kupfer, Salbei,
  Eisblau, Lavendel. Alle neun Akzente funktionieren unabhängig vom Farbstil.
- **Dichte:** Kompakt, Normal (Standard), Weit – bestimmt Kartengröße und Reihenabstand.
- **Reihenanzahl pro Seite:** Automatisch (Standard, abhängig von Dichte/Layout), 2, 3 oder 4
  Reihen. Im Profil *Leicht* bleibt es bei maximal 2 aktiven Remote-Reihen.
- **Region:** Deutschland (Standard), Österreich, Schweiz.
- **Bevorzugte Anbieter:** max. zwei Dienste (Netflix, Amazon Prime Video, Disney Plus, Apple TV+);
  verifizierte Deutschland-IDs 8/9/337/350.
- **Animationen:** an (Standard) / aus; **Hintergrundintensität:** dezent / mittel / stark.

### Layout
- **Kartenformat:** Poster oder Querformat (Standard in 2.0).
- **Layoutmodus:** *Hero + Reihen* (Standard) oder *Nur Reihen* (Hero-Bereich aus).
- **Layout-Presets:**
  - **Preset Netflix** (Standard): Profil Leicht, Hero + Reihen, Querformat, Dichte Normal,
    2 Reihen, Hintergrund mittel, Akzent Cyan, Farbstil Neon.
  - **Preset Kino:** Profil Kino, Nur Reihen, Poster, Dichte Normal, 3 Reihen, Hintergrund stark,
    Akzent Bernstein, Farbstil Graphit.
  - **Preset Kompakt:** Profil Ausgewogen, Nur Reihen, Poster, Dichte Kompakt, Reihenanzahl
    automatisch (4), Hintergrund dezent, Animation aus.
  - **Preset Nur Poster:** Profil Ausgewogen, Nur Reihen, Poster, Dichte Normal, 3 Reihen.
  - **Preset Hero + Poster:** Profil Ausgewogen, Hero + Reihen, Poster, Dichte Normal, 2 Reihen,
    Akzent Violett, Farbstil Neon.
- **Zurücksetzen:** Darstellung, Menü, Reihen, Quellen sowie „Alle Einstellungen auf Standard“.

### Menü
- Einträge ein-/ausblenden, **umbenennen** (eigener Name je Eintrag, Standard sonst), Reihenfolge
  *Standard* oder *Persönlich zuerst* (Meine Liste/Suche oben).

### Reihen
- Katalogreihen ein-/ausblenden und **umbenennen**.
- **Reihenfolge je Seite:** Start (Standard / Kino zuerst), Filme (Standard / Trend zuerst / Beliebt
  zuerst), Serien (Standard / Laufende zuerst / Neu zuerst), Anbieter (Standard / Eigene Anbieter
  zuerst).

### Quellen
- **Quelle pro Katalogreihe:** Jede der 8 Katalogreihen kann per Tippen zwischen den vier
  verifizierten TMDb-Helper-Routen dieser Gruppe wechseln (Filme: Im Trend / Aktuell im Kino /
  Beliebt / Highlights; Serien: Im Trend / Laufende Serien / Highlights / Neu gestartete Serien).
  Es werden nur Routen aus der Integrationsmatrix verwendet; „Quellen zurücksetzen“ stellt die
  Standardquellen wieder her. Der Hero reflectiert auch hier den fokussierten Titel ohne
  Zusatzabfrage.

### Standardwerte (frische Installation)

| Schlüssel | Standard | Bedeutung |
|---|---|---|
| `vesper_profile` | `leicht` | Grafikprofil Leicht |
| `vesper_colorstyle` | `neon` | Farbstil Futuristisch (Neon) |
| `vesper_accent` | `cyan` | Akzent Cyan |
| `vesper_layoutmode` | `hero` | Hero + Reihen |
| `vesper_density` | `normal` | Dichte Normal |
| `vesper_cardformat` | `landscape` | Querformat (16:9) |
| `vesper_rowcount` | leer (Automatisch) | Reihenanzahl aus Dichte/Layout |
| `vesper_bgintensity` | `medium` | Hintergrundintensität mittel |
| `vesper_region` | `DE` | Region Deutschland |
| `vesper_order_*` | leer (Standard) | Standard-Reihenfolge je Seite |
| `vesper_src_*` | leer (Standardroute) | Standardquelle je Katalogreihe |

Einstellungen liegen in `userdata/addon_data/skin.vesper/settings.xml` und überleben Updates des
Skins, weil ausschließlich neue Schlüssel hinzukommen und bestehende Schlüssel nie umbenannt oder
gelöscht werden. Ein von 1.0.0 gespeicherter Wert (z. B. `vesper_cardformat=poster`,
`vesper_accent=amber`) bleibt erhalten; neue Optionen fallen ohne eigenen Wert auf den obigen
Standard zurück. Eine Migration ist nicht nötig (siehe Testbericht, Abschnitt Migration).

## 7. TMDb-Katalog, Region und Anbieter

- **Region** wird bei allen Discover-Reihen als `region`/`watch_region` übergeben. Die Standardreihen
  von TMDb Helper (Im Trend, Beliebt, Aktuell im Kino, Laufende Serien) verwenden Sprache/Land aus
  TMDb Helpers eigener Spracheinstellung (dort `de-DE` wählen).
- **Anbieter:** Reihen heißen bewusst **„Aktuelle Titel bei …“** (nach Beliebtheit, Abo = flatrate)
  und **„Leihe & Kauf bei …“** (rent|buy); keine „Neu im Streaming“-Reihe mit erfundenem Datum.
- Es wird **keine** Wiedergabe über Anbieter-Treffer versprochen, kein DRM umgangen und keine
  Zugangsdaten hinterlegt.

## 8. Erster Start und Trakt

Beim ersten Start erscheint der Dialog **„Trakt verbinden“ / „Später“** (unverändert aus 1.0.0):

- **Später** schließt den Dialog und merkt sich das dauerhaft.
- **Trakt verbinden** öffnet TMDb Helpers Einrichtungsweg
  (`open_sync_provider_settings` für `script.module.tmdbhelper.sync.trakt`). VESPER liest nur
  `TMDbHelper.SyncActions.IsAvailable`. Später erreichbar unter **Einstellungen → Konten**.

## 9. Bekannte Einschränkungen (ehrlich)

- Die Live-Prüfung der Laufzeitumgebung ist in `docs/Testbericht.md` genau beschrieben (inkl.
  Sandbox-Grenzen). Ein vollständiges Fernbedienungs-Abnahmeprotokoll auf echter Hardware steht aus.
- PVR-, Musik-, Bilder- und Spiel-Fenster sind als Basis-Layouts vorhanden, damit Kodi keine
  Skin-Brüche zeigt; sie sind nicht gestalterisch durchgearbeitet.
- Listenkarten zeigen Titel einzeilig gekürzt (Kodi-List-Listenlabel unterstützt keinen
  mehrzeiligen Umbruch); volle Titel und Beschreibung stehen im Hero bzw. auf der Detailseite.
