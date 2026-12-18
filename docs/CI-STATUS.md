# Automatisierter Build

Der Workflow `.github/workflows/vesper-build.yml` baut den Skin mit `python build/build.py`.

Bei erfolgreichem Lauf entstehen die Artefakte `VESPER-Kodi-Skin` (installierbares ZIP) und `VESPER-validation-report` (JSON-Prüfbericht). Artefakte sind 14 Tage verfügbar und können auf der GitHub-Actions-Seite des jeweiligen Laufs heruntergeladen werden.

Ein erfolgreicher CI-Lauf prüft Generatoren, SVG-Rendering, XML-/Include-/String-/Asset-Validierung und ZIP-Struktur. Er ersetzt keinen Live-Test in Kodi auf echter TV-Hardware.
