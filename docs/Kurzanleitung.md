# VESPER – Kurzanleitung (Deutsch)

VESPER ist ein eigenständiger, für Fernbedienung gebauter Skin für **Kodi 21 Omega** (xbmc.gui 5.17.0).
Gestaltung: dunkles Graphit, warmes Weiß, ein zurückhaltender Bernstein-Akzent, schmale Fokuslinie mit
klarer Kontur, kompakte Titelzeile, flache Navigationsleiste.

## 1. Installation

1. `skin.vesper-1.0.0.zip` herunterladen.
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

- **Pflicht:** Kodi 21.x (getestet: Kodi 21.3 Omega, xbmc.gui 5.17.0).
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

## 3. Erster Start und Trakt

Beim ersten Start erscheint ein einzelner VESPER-Dialog **„Trakt verbinden“ / „Später“**:

- **Später** schließt den Dialog und merkt sich das dauerhaft – er erscheint nicht wieder.
- **Trakt verbinden** öffnet TMDb Helpers eigenen Einrichtungsweg
  (`open_sync_provider_settings` für `script.module.tmdbhelper.sync.trakt`). Dort findet die
  Anmeldung und Token-Speicherung statt. VESPER liest nur den von TMDb Helper gesetzten
  Fensterstatus `TMDbHelper.SyncActions.IsAvailable`.

Später erreichbar unter **Einstellungen → Konten**: Verbindungsstatus, „Trakt in TMDb Helper
einrichten“, TMDb-Helper-Einstellungen und „Trakt-Dialog erneut zeigen“. Der Status wird von TMDb Helper
beim Start, beim Wechsel der Sync-Auswahl und danach alle zehn Minuten aktualisiert; VESPER erfindet
kein eigenes Statussignal.

Nach erfolgreicher Verbindung erscheinen unter **Meine Liste** die persönlichen Reihen – semantisch
getrennt: *Weiter ansehen* (Fortsetzungspunkt), *Nächste Episoden*, *Meine Watchlist*, *Zuletzt gesehen*
(Verlauf), *Favoriten*, *Empfehlungen*. Ohne Trakt zeigt dieselbe Seite lokale Bibliotheksreihen
(Weiterschauen, Zuletzt hinzugefügt, Neue Episoden) statt leerer persönlicher Reihen.

## 4. Navigation per Fernbedienung

- Linke Leiste: schmal (nur Icons). Hat sie Fokus, klappt sie über die Hintergrundebene auf und zeigt
  Beschriftungen. Die Inhaltsfläche beginnt fest bei 360 px und springt nicht.
- Einträge: **Start, Filme, Serien, Anbieter, Suche, Meine Liste, Einstellungen** (einzelne Einträge lassen
  sich unter Einstellungen → Menü ausblenden).
- Rechts vom Menü springt in die erste Inhaltsreihe; links am Reihenanfang zurück ins Menü; oben/unten
  wechselt die Reihe. Karten öffnen die Detailansicht (TMDb Helper), Wiedergabe erst dort.
- Zurück von Detail oder Wiedergabe kehrt zur vorherigen Position zurück (Kodi-Window-Stack; jede Reihe
  merkt sich zusätzlich ihre eigene horizontale Position).
- Reihen werden erst gezeigt, wenn sie Treffer haben; leere Reihen zeigen „Keine Titel gefunden“ und
  lassen sich immer verlassen (links → Menü), es gibt keine Fokusfallen.
- Die optionale Menüreihenfolge („Persönlich zuerst“) setzt Meine Liste und Suche an den Anfang.

## 5. Suche

**Suche** trennt Film und Serie: drei Schaltflächen *Filme durchsuchen*, *Serien durchsuchen*,
*Filme und Serien durchsuchen*. TMDb Helper öffnet dafür seine eigene Suchabfrage (Bildschirmtastatur
des Skins); Ergebnisse erscheinen in der Video-Ansicht.

## 6. TMDb-Katalog, Region und Anbieter

- **Region** (Einstellungen → Einfach → Region, Start **Deutschland**): wird bei allen
  Discover-Reihen als `region`/`watch_region` übergeben. Die Standardreihen von TMDb Helper
  (Im Trend, Beliebt, Aktuell im Kino, Laufende Serien) verwenden Sprache/Land aus TMDb Helpers
  eigenem Spracheinstellung (dort `de-DE` wählen, damit Kino- und Anbietersuche zu Deutschland passen).
- **Anbieter** (max. zwei bevorzugte Dienste, Einstellungen → Einfach): Netflix, Amazon Prime Video,
  Disney Plus, Apple TV+ – nur für Deutschland verifizierte TMDb-Provider-IDs (8, 9, 337, 350).
  Reihen heißen bewusst **„Aktuelle Titel bei …“** (nach Beliebtheit sortiert, Abo = flatrate) und, wo
  sinnvoll, **„Leihe & Kauf bei …“** (rent|buy). TMDb liefert kein verlässliches Datum „seit wann im
  Katalog“; deshalb gibt es keine „Neu im Streaming“-Reihe mit erfundenem Datum, sondern die korrekt
  benannte Ersatzreihe. Die Anbieterliste zeigt außerdem TMDb Helpers `watch_providers`-Ordner.
- Es wird **keine** Wiedergabe über Anbieter-Treffer versprochen, kein DRM umgangen und keine
  Zugangsdaten hinterlegt. Wiedergabe läuft nur über deine Bibliothek oder konfigurierte Player in
  TMDb Helper.

## 7. Grafikprofile und Anpassung

**Einfach** (Einstellungen → Einfach):
- **Grafikprofil:** *Leicht* (Standard; statischer Hintergrund, keine Animation, kein Blur, keine
  Autoplay-Trailer, kleine Kartenauflösung, **maximal zwei aktive Remote-Reihen pro Ansicht**),
  *Ausgewogen* (kurze Übergänge, verzögertes Fanart), *Kino* (reichhaltiger, weiterhin ohne Autoplay).
- **Akzentfarbe:** Bernstein, Kupfer, Salbei, Eisblau, Lavendel.
- **Dichte:** Kompakt (4 Reihen), Normal (3), Weit (2).
- **Animationen** ein/aus; **Hintergrundintensität** dezent/mittel/stark.
- **Region** und bevorzugte Anbieter.

**Erweitert**:
- **Menü:** Einträge ein-/ausblenden, Reihenfolge (Standard oder „Persönlich zuerst“).
- **Reihen:** Katalogreihen ein-/ausblenden und umbenennen (über die Tastatur-Eingabe von Kodi).
- **Layout:** Kartenformat Poster/Querformat, Presets **Kino**, **Kompakt**, **Nur Poster**,
  getrennte Resets für Menü, Reihen, Darstellung sowie „Alle Einstellungen auf Standard“.

Einstellungen liegen in `userdata/addon_data/skin.vesper/settings.xml` und überleben Updates des
Skins, weil ausschließlich neue Schlüssel hinzukommen und bestehende Schlüssel nie umbenannt oder
gelöscht werden. Neue Optionen mit leerem Wert behandeln im XML den Standard; eine Migration ist
deshalb nicht nötig (siehe Testbericht, Abschnitt Migration).

## 8. Bekannte Einschränkungen (ehrlich)

- Nicht in jeder Kodi-Laufzeitumgebung wurden alle Fernbedienungsszenarien live nachgefahren; die
  vollständige Abnahmeliste steht im Testbericht.
- PVR-, Musik-, Bilder- und Spiel-Fenster sind als Basis-Layouts vorhanden, damit Kodi keine
  Skin-Brüche zeigt; sie sind nicht gestalterisch durchgearbeitet.
- Ein eigenes Live-Testsignal für Trakt existiert nicht (TMDb Helpers dokumentierter Fensterstatus
  wird genutzt; Aktualisierung bis zu 10 Minuten).
