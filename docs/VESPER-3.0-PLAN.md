# VESPER 3.0 – Entwicklungsplan

Stand: 2026-12-17  
Ausgangsbasis: `main` / VESPER 2.0.0  
Arbeitsbranch: `task/vesper-3.0`

## Zielbild

VESPER 3.0 wird eine eigenständige, futuristische Cinema-Oberfläche. Das bisherige Neon-/Graphit-Erscheinungsbild ist nicht das Ziel für 3.0: Die neue visuelle Identität erhält eine neue Farbwelt, eigene Wort-/Bildmarke, eine konsistente Icon-Familie und neu gestaltete Fokus-, Karten-, Dialog- und Hintergrundgrafiken.

Die Navigation bleibt links vertikal und fährt bei Fokus kontrolliert aus. Der Inhaltsbereich verschiebt sich dabei nicht sprunghaft. Die Bedienlogik orientiert sich an den bewährten Strukturen von Bingie und Arctic Zephyr, ohne deren Gestaltung oder Assets zu kopieren.

## Bedienung auf TV, Tablet und Smartphone

VESPER verwendet eine gemeinsame Kodi-native Bedienoberfläche. Jede Aktion muss sowohl per Fernbedienungsfokus als auch über Maus/Touch erreichbar sein; es gibt keine getrennte, unvollständige Touch-Ersatzoberfläche.

- Android TV: vollständige D-Pad-Navigation (hoch/runter/links/rechts), OK/Select und Zurück; jede interaktive Fläche hat einen sichtbaren Fokuszustand und nachvollziehbare Fokuspfade.
- Tablet/Smartphone: native Kodi-Maus-/Touch-Aktivierung auf denselben Buttons, Listen, Schaltern und Menüpunkten; keine rein dekorativen Klickflächen.
- Interaktive Ziele in Dialogen und Einstellungen werden auf mindestens ca. 72 Referenzpixel Höhe gebracht, wo die Kodi-Layoutstruktur es zulässt; Listenabstände verhindern versehentliche Fehleingaben.
- Poster und Fanart bleiben visuelle Inhalte und dürfen keine Bedienfläche überdecken oder Touch-Eingaben abfangen.
- Layouts müssen bei schmalen/hochkantigen Ansichten auf Überläufe, abgeschnittene Bedienelemente und erreichbare Zurück-/Schließen-Aktionen geprüft werden.
- Die Referenzauflösung 1920×1080 wird von Kodi skaliert; Skalierung allein gilt nicht als Nachweis für Smartphone-Kompatibilität. Geräteabnahme ist separat erforderlich.

## Nicht verhandelbare Produktziele

- Kodi 21 Omega, Add-on-ID `skin.vesper`, Android TV mit Fernbedienung sowie Tablets/Smartphones per Touch.
- Die Oberfläche muss auch auf älteren/leistungsschwächeren Geräten nutzbar bleiben.
- Fokus ist jederzeit eindeutig sichtbar: Kontrast, Form und Bewegung – nicht nur Farbe.
- Keine erzwungenen Autoplay-Vorschauen, keine unnötigen Daueranimationen und keine Hintergrundabfragen beim bloßen Fokuswechsel.
- Vollständige Anpassbarkeit: Menüeinträge, Reihenfolge, Sichtbarkeit, Layout, Dichte, Kartenformat, Akzent-/Farbthema, Hintergrund, Animationen und Quellen.
- Alle neuen sichtbaren Texte werden in Deutsch und Englisch gepflegt.
- Bestehende `vesper_*`-Einstellungen und Nutzerkonfigurationen bleiben bei Updates erhalten.

## Umsetzungsphasen

### Bereits im Branch umgesetzt
- Erste Lumen-Bildmarke, Wortmarke, Splash- und Hero-Grafik.
- Eigenstaendige SVG-Navigationssymbole fuer alle sieben Hauptpunkte.
- Lumen-Rail mit Brand-Mark im kompakten Zustand und Wortmarke/Panel im Fokuszustand.
- Lumen-Farbwerte fuer Oberflaechen, Text und Fokus; sichtbare Bezeichnung in DE/EN.
- Build-Generator rendert das neue Rail-Brand-Mark als PNG fuer Kodi.



### Phase 0 – Fundament und reproduzierbare Builds
- GitHub Actions baut und validiert den Skin bei Push und Pull Request.
- Das ZIP wird als herunterladbares Workflow-Artefakt veröffentlicht.
- Add-on-Metadaten verweisen auf dieses Repository.
- `main` bleibt stabil; Entwicklung erfolgt ausschließlich auf diesem Branch und später per Pull Request.

### Phase 1 – Visuelle Identität
- Neue VESPER-Wortmarke, App-Icon und Startgrafik.
- Eigene, zusammenhängende SVG-Icon-Familie für Navigation, Medienarten, Aktionen und Status.
- Neues Designsystem mit Flächen, Typografie, Abständen, Fokuszuständen und Bewegungsregeln.
- Alte Neon-/Kupfer-/Orange-Anmutung wird nicht einfach weitergeführt.

### Phase 2 – Kernoberfläche
- Ausfahrende linke Navigationsleiste mit klaren Zuständen (eingeklappt, fokussiert, geöffnet).
- Neu gestaltete Startseite mit Hero-Bereich und konfigurierbaren Medienreihen.
- Eigenständige Film-, Serien-, Anbieter-, Suche- und Merkliste-Seiten.
- Einheitliche Detailansicht und Dialoge.

### Phase 3 – Anpassbarkeit und Integration
- Einstellungsoberfläche mit verständlichen Vorschauen und sicheren Standardwerten.
- TMDb Helper / Trakt bleiben optionale Integrationen; lokale Kodi-Bibliothek bleibt ohne Add-ons nutzbar.
- Keine erfundenen Plugin-Routen oder Zugangsdaten.

### Phase 4 – Stabilität und Freigabe
- Statische XML-/Include-/String-/Asset-Prüfung in CI.
- ZIP-Installationsstruktur automatisiert prüfen.
- Kodi-Live-Abnahme auf 1080p und 4K sowie auf schwächerer Hardware.
- Fokusnavigation, Zurück-Verhalten, Dialoge, Settings-Migration, Offline-Fallback und echte Katalogdaten testen.
- Erst nach bestandener Abnahme Versionsnummer auf 3.0.0 setzen.

## Abnahmekriterien

1. ZIP installiert und aktiviert sich in Kodi 21 Omega ohne schwarzen/leeren Bildschirm.
2. Keine fehlenden Texturen, Includes, Labels oder XML-Fehler im Kodi-Log.
3. Jede sichtbare Navigation und Aktion ist sowohl mit einer Fernbedienung als auch per Touch/Maus erreichbar.
4. Beim Öffnen/Schließen der Rail bleibt der Fokus nachvollziehbar und der Content wird nicht verdeckt.
5. Alle Einstellungen lassen sich ändern, speichern, nach Neustart wiederherstellen und gezielt zurücksetzen.
6. Das Leicht-Profil bleibt auf maximal zwei aktive Remote-Reihen begrenzt.
7. Keine Regression bei TMDb-Helper-, Trakt- und lokalen Bibliotheks-Fallbacks.
8. CI erzeugt ein installierbares ZIP; Live-Kodi-Tests werden getrennt dokumentiert.
9. Dialog- und Einstellungsziele sind ausreichend groß für Touch und bleiben per D-Pad präzise fokussierbar.
10. Hochkant- und schmale Ansichten zeigen keine abgeschnittenen Aktionen; falls Kodi/Device dies nicht unterstützt, wird die Einschränkung dokumentiert.

## Bekannte offene Risiken aus 2.0.0

- Reale TMDb-/Trakt-Katalogdaten und der komplette Einstellungsfluss müssen erneut live getestet werden.
- 720p, 4K, Safe Areas, Speicherverbrauch und ältere Android-TV-Geräte sind nicht durch statische Prüfungen abgedeckt.
- Die neue Optik darf nicht auf Kosten der Fokusnavigation oder der Leicht-Profil-Performance gehen.
