# Abschlussbericht VESPER 1.0.0

Stand: 2026-12-17 · Add-on-ID `skin.vesper` · Version 1.0.0 · xbmc.gui 5.17.0 · Kodi 21 Omega
Übergabeartefakt: `dist/skin.vesper-1.0.0.zip` (genau ein Ordner `skin.vesper/` auf ZIP-Root, 175 Einträge).

## Ergebnis in drei Kategorien

### A. Umgesetzt und in Kodi 21.3 getestet
- Installation/Erkennung des Skins in Kodi 21.3 (Flatpak-Binary, Software-GL, Xvfb 1920×1080); Laden von `Includes.xml`, `Font.xml`, `Timers.xml`, `Startup.xml`, `Home.xml` ohne Skin-Fehler (`skin loaded...`).
- Startseite mit Hintergrund-Startgrafik, konfigurierter Akzentfarbe, eingeklappter Icon-Leiste und aufgeklappter Beschriftung bei Fokus; Kopfzeile mit Uhrzeit (Beleg: `screenshots/kodi21_home_trakt_dialog_en.png`).
- Trakt-Erststart-Dialog (ID 1106) mit „Trakt verbinden“ / „Später“; „Später“ setzt den Merker dauerhaft (`vesper_trakt_dismissed=true` in `addon_data/skin.vesper/settings.xml`), beim Neustart erscheint der Dialog nicht wieder (`screenshots/kodi21_home_after_later_en.png`).
- Fehlende-/deaktivierte-TMDb-Helper-Karte mit „Add-on installieren“ und „Zu Einstellungen“; Oberfläche bleibt bedienbar.
- Persistieren der Skin-Standardwerte für Profil/Akzent/Dichte/Region/Kartenformat/Intensität.
- Gefundener und behobener Fehler: XML-Kommentar im Include-Text (`Skin has invalid include`) — Validator prüft das jetzt.

### B. Umgesetzt und nur statisch geprüft (nicht live in Kodi durchgespielt)
- Alle Fenster/Includes/Variablen: 88 XML-Dateien wohlgeformt; 46 Include-Definitionen rekursiv aufgelöst; 2.496 Textur-Verweise vorhanden; Control-IDs und Fokus-/Navigationsziele eindeutig/vorhanden; 240 Strings in de_DE und en_GB; Manifest korrekt; ZIP-Struktur korrekt (Validator: 0 Fehler, 0 Warnungen).
- Navigation/Startseite/Filme/Serien/Anbieter/Suche/Meine Liste: Profil- und Dichte-Decks (Leicht max. 2 Remote-Reihen, Kompakt 4, Normal 3, Weit 2; Kartenformat Poster/Querformat).
- Katalogreihen über TMDb Helper 6.22.9 (Routen/Parameter aus Quellcode und per TMDb-API geprüft, siehe `docs/Integrationsmatrix.md`), Anbieter-IDs DE (8, 9, 337, 350), Abo- und Leihe/Kauf-Reihen, Suche Film/Serie/Beides.
- Trakt-Pfad (Einrichtung über `open_sync_provider_settings` für `script.module.tmdbhelper.sync.trakt` 1.3.8, Status über `TMDbHelper.SyncActions.IsAvailable`), persönliche Reihen (Weiterschauen, Nächste Episoden, Watchlist, Verlauf, Favoriten, Empfehlungen) und lokale Fallback-Reihen.
- Einstellungen Einfach/Erweitert: Grafikprofil, Akzent (5), Dichte, Region, 2 Anbieter, Animation, Hintergrundintensität, Menü ein-/ausblenden + Reihenfolge, Reihen ein-/ausblenden + umbenennen, Kartenformat, Presets Kino/Kompakt/Nur Poster, getrennte Resets.
- Dialoge/OSD-Systemfenster (Confirm, Notification, Busy, Select, Keyboard, Numeric, Slider, VolumeBar, SeekBar, VideoOSD, PlayerControls, VideoInfo, AddonSettings, Settings-Category, Kalibrierung, Basis-Layouts für Medien/PVR/Musik/Bilder).

### C. Nicht verfügbar oder nicht verifiziert
- Live durchgespielte Fernbedienungs-Szenarien über Detail-/Wiedergabe-Rückkehr, alle Einstellungsseiten, TMDb-Helper-Reihen mit echten Inhalten und Trakt-Anmeldung (Laufzeitumgebung verlor nach mehreren Starts die Software-GL-Bildausgabe – auch mit frischem Estuary-Profil; siehe `docs/Testbericht.md`).
- Startzeiten, Speicherverbrauch, Anzahl Katalogaufrufe je Ansicht, Estuary-Vergleich: nicht gemessen, daher keine Leistungsaussagen.
- 720p/4K-Skalierung, TV-Safe-Areas auf Overscan-Geräten, echte Hardware, deutsches UI-Rendering mit Kodi-Sprachpaket (Strings vorhanden, statisch geprüft).
- „Unsichtbar ≠ ungeladen“-Logprobe mit TMDb Helper (statisch durch `<include condition=…>` statt `<visible>` gelöst: Reihen über dem Profilbudget entstehen gar nicht erst).
- Live-Test von Trakt/Offline/Region-Wechsel; manuelle Abnahmeliste in `docs/Testbericht.md` §5.

## Erzeugte Dateien (Reporoot `~/repos/vesper-skin`)

### Paket und Dokumentation
| Datei | Bytes |
|---|---:|
| `README.md` | 2.720 |
| `build/__pycache__/validate.cpython-312.pyc` | 27.175 |
| `build/build.py` | 8.340 |
| `build/gen_dialogs.py` | 46.017 |
| `build/gen_pages.py` | 28.041 |
| `build/gen_settings.py` | 19.552 |
| `build/gen_windows.py` | 39.844 |
| `build/validate.py` | 18.075 |
| `dist/skin.vesper-1.0.0.zip` | 1.721.948 |
| `docs/Integrationsmatrix.md` | 11.380 |
| `docs/Kurzanleitung.md` | 7.989 |
| `docs/Lizenzhinweise.md` | 3.883 |
| `docs/Testbericht.md` | 9.676 |
| `docs/validation-report.json` | 224 |
| `graphics/src/icons/account.svg` | 262 |
| `graphics/src/icons/add.svg` | 218 |
| `graphics/src/icons/audio.svg` | 311 |
| `graphics/src/icons/check.svg` | 228 |
| `graphics/src/icons/chevron-down.svg` | 222 |
| `graphics/src/icons/chevron-left.svg` | 225 |
| `graphics/src/icons/chevron-right.svg` | 224 |
| `graphics/src/icons/chevron-up.svg` | 223 |
| `graphics/src/icons/clock.svg` | 254 |
| `graphics/src/icons/close.svg` | 238 |
| `graphics/src/icons/episode.svg` | 267 |
| `graphics/src/icons/error.svg` | 297 |
| `graphics/src/icons/external.svg` | 250 |
| `graphics/src/icons/favorite.svg` | 286 |
| `graphics/src/icons/forward.svg` | 297 |
| `graphics/src/icons/info.svg` | 296 |
| `graphics/src/icons/lock.svg` | 292 |
| `graphics/src/icons/movie.svg` | 283 |
| `graphics/src/icons/nav-home.svg` | 251 |
| `graphics/src/icons/nav-movies.svg` | 324 |
| `graphics/src/icons/nav-mylist.svg` | 277 |
| `graphics/src/icons/nav-providers.svg` | 384 |
| `graphics/src/icons/nav-search.svg` | 257 |
| `graphics/src/icons/nav-settings.svg` | 367 |
| `graphics/src/icons/nav-shows.svg` | 288 |
| `graphics/src/icons/offline.svg` | 305 |
| `graphics/src/icons/pause.svg` | 224 |
| `graphics/src/icons/play.svg` | 162 |
| `graphics/src/icons/progress.svg` | 292 |
| `graphics/src/icons/radio_off.svg` | 171 |
| `graphics/src/icons/radio_on.svg` | 233 |
| `graphics/src/icons/rewind.svg` | 298 |
| `graphics/src/icons/season.svg` | 287 |
| `graphics/src/icons/series.svg` | 284 |
| `graphics/src/icons/similar.svg` | 285 |
| `graphics/src/icons/skip-next.svg` | 264 |
| `graphics/src/icons/skip-prev.svg` | 265 |
| `graphics/src/icons/spinner.svg` | 231 |
| `graphics/src/icons/star.svg` | 233 |
| `graphics/src/icons/stop.svg` | 180 |
| `graphics/src/icons/subtitles.svg` | 308 |
| `graphics/src/icons/trailer.svg` | 290 |
| `graphics/src/svg/avatar_placeholder.svg` | 335 |
| `graphics/src/svg/badge_bg.svg` | 177 |
| `graphics/src/svg/bar_bg.svg` | 156 |
| `graphics/src/svg/bar_fill.svg` | 156 |
| `graphics/src/svg/btn_focus.svg` | 223 |
| `graphics/src/svg/btn_nofocus.svg` | 183 |
| `graphics/src/svg/cal_br.svg` | 226 |
| `graphics/src/svg/cal_ratio.svg` | 228 |
| `graphics/src/svg/cal_reset.svg` | 223 |
| `graphics/src/svg/cal_sub.svg` | 159 |
| `graphics/src/svg/cal_tl.svg` | 224 |
| `graphics/src/svg/dialog_bg.svg` | 284 |
| `graphics/src/svg/episode_placeholder.svg` | 298 |
| `graphics/src/svg/fanart_default.svg` | 1.267 |
| `graphics/src/svg/focus_frame.svg` | 219 |
| `graphics/src/svg/focus_inner.svg` | 193 |
| `graphics/src/svg/focus_line.svg` | 158 |
| `graphics/src/svg/focus_underline.svg` | 154 |
| `graphics/src/svg/hero_default.svg` | 1.008 |
| `graphics/src/svg/icon.svg` | 628 |
| `graphics/src/svg/landscape_placeholder.svg` | 388 |
| `graphics/src/svg/panel_bg.svg` | 174 |
| `graphics/src/svg/poster_frame.svg` | 216 |
| `graphics/src/svg/poster_frame_focus.svg` | 317 |
| `graphics/src/svg/poster_placeholder.svg` | 785 |
| `graphics/src/svg/scrim_bottom.svg` | 352 |
| `graphics/src/svg/scrim_left.svg` | 412 |
| `graphics/src/svg/scroll_bar.svg` | 156 |
| `graphics/src/svg/scroll_bg.svg` | 156 |
| `graphics/src/svg/splash.svg` | 611 |
| `graphics/src/svg/test_pattern.svg` | 149 |
| `graphics/src/svg/tick.svg` | 151 |
| `graphics/src/svg/white.svg` | 135 |
| `graphics/src/svg/wordmark.svg` | 295 |
| `screenshots/kodi21_home_after_later_en.png` | 71.195 |
| `screenshots/kodi21_home_trakt_dialog_en.png` | 88.177 |
| `skin.vesper/LICENSE.txt` | 18.912 |
| `skin.vesper/addon.xml` | 1.627 |
| `skin.vesper/changelog.txt` | 929 |
| `skin.vesper/colors/defaults.xml` | 861 |
| `skin.vesper/language/resource.language.de_de/strings.po` | 17.099 |
| `skin.vesper/language/resource.language.en_gb/strings.po` | 15.899 |
| `skin.vesper/resources/fanart.jpg` | 72.348 |
| `skin.vesper/resources/icon.png` | 26.000 |

### Skin-Quellcode (`skin.vesper/xml/`, 85 Dateien)
- `AddonBrowser.xml`
- `Custom_1100_VesperMovies.xml`
- `Custom_1101_VesperShows.xml`
- `Custom_1102_VesperProviders.xml`
- `Custom_1103_VesperMylist.xml`
- `Custom_1104_VesperSearch.xml`
- `Custom_1105_VesperSettings.xml`
- `Custom_1106_VesperTrakt.xml`
- `DialogAddonInfo.xml`
- `DialogAddonSettings.xml`
- `DialogBusy.xml`
- `DialogButtonMenu.xml`
- `DialogColorPicker.xml`
- `DialogConfirm.xml`
- `DialogContextMenu.xml`
- `DialogExtendedProgressBar.xml`
- `DialogFullScreenInfo.xml`
- `DialogGameControllers.xml`
- `DialogKeyboard.xml`
- `DialogMediaSource.xml`
- `DialogMusicInfo.xml`
- `DialogNotification.xml`
- `DialogNumeric.xml`
- `DialogPVRChannelGuide.xml`
- `DialogPVRChannelManager.xml`
- `DialogPVRChannelsOSD.xml`
- `DialogPVRGroupManager.xml`
- `DialogPVRGuideControls.xml`
- `DialogPVRGuideSearch.xml`
- `DialogPVRInfo.xml`
- `DialogPVRRadioRDSInfo.xml`
- `DialogPictureInfo.xml`
- `DialogPlayerProcessInfo.xml`
- `DialogSeekBar.xml`
- `DialogSelect.xml`
- `DialogSettings.xml`
- `DialogSlider.xml`
- `DialogSubtitles.xml`
- `DialogTextViewer.xml`
- `DialogVideoInfo.xml`
- `DialogVideoManager.xml`
- `DialogVolumeBar.xml`
- `EventLog.xml`
- `FileBrowser.xml`
- `FileManager.xml`
- `Font.xml`
- `GameOSD.xml`
- `Home.xml`
- `Includes.xml`
- `Includes_Rows.xml`
- `Includes_Settings.xml`
- `LoginScreen.xml`
- `MusicOSD.xml`
- `MusicVisualisation.xml`
- `MyFavourites.xml`
- `MyGames.xml`
- `MyMusicNav.xml`
- `MyMusicPlaylistEditor.xml`
- `MyPVRChannels.xml`
- `MyPVRGuide.xml`
- `MyPVRRecordings.xml`
- `MyPVRSearch.xml`
- `MyPVRTimers.xml`
- `MyPics.xml`
- `MyPlaylist.xml`
- `MyPrograms.xml`
- `MyVideoNav.xml`
- `MyWeather.xml`
- `PlayerControls.xml`
- `Pointer.xml`
- `Settings.xml`
- `SettingsCategory.xml`
- `SettingsProfile.xml`
- `SettingsScreenCalibration.xml`
- `SettingsSystemInfo.xml`
- `SkinSettings.xml`
- `SlideShow.xml`
- `SmartPlaylistEditor.xml`
- `SmartPlaylistRule.xml`
- `Startup.xml`
- `Timers.xml`
- `Variables.xml`
- `VideoFullScreen.xml`
- `VideoOSD.xml`
- `VideoOSDBookmarks.xml`

### Laufzeittexturen (`skin.vesper/media/`, 76 Dateien; gerendert aus `graphics/src/*.svg`)
`backgrounds/fanart_default.png`, `backgrounds/hero_default.png`, `backgrounds/panel_bg.png`, `backgrounds/scrim_bottom.png`, `backgrounds/scrim_left.png`, `backgrounds/splash.png`, `badges/badge_bg.png`, `branding/wordmark.png`, `buttons/btn_focus.png`, `buttons/btn_nofocus.png`, `calibrate/cal_br.png`, `calibrate/cal_ratio.png`, `calibrate/cal_sub.png`, `calibrate/cal_tl.png`, `calibrate/reset.png`, `colors/white.png`, `dialogs/dialog_bg.png`, `focus/focus_frame.png`, `focus/focus_inner.png`, `focus/focus_line.png`, `focus/focus_underline.png`, `focus/tick.png`, `frames/poster_frame.png`, `icons/account.png`, `icons/add.png`, `icons/audio.png`, `icons/check.png`, `icons/chevron-down.png`, `icons/chevron-left.png`, `icons/chevron-right.png`, `icons/chevron-up.png`, `icons/clock.png`, `icons/close.png`, `icons/episode.png`, `icons/error.png`, `icons/external.png`, `icons/favorite.png`, `icons/forward.png`, `icons/info.png`, `icons/lock.png`, `icons/movie.png`, `icons/nav-home.png`, `icons/nav-movies.png`, `icons/nav-mylist.png`, `icons/nav-providers.png`, `icons/nav-search.png`, `icons/nav-settings.png`, `icons/nav-shows.png`, `icons/offline.png`, `icons/pause.png`, `icons/play.png`, `icons/progress.png`, `icons/radio_off.png`, `icons/radio_on.png`, `icons/rewind.png`, `icons/season.png`, `icons/series.png`, `icons/similar.png`, `icons/skip-next.png`, `icons/skip-prev.png`, `icons/spinner.png`, `icons/star.png`, `icons/stop.png`, `icons/subtitles.png`, `icons/trailer.png`, `placeholder/avatar.png`, `placeholder/episode.png`, `placeholder/landscape.png`, `placeholder/landscape_light.png`, `placeholder/poster.png`, `placeholder/poster_light.png`, `progress/bar_bg.png`, `progress/bar_fill.png`, `progress/scroll_bar.png`, `progress/scroll_bg.png`, `splash.png`

### Quellen (SVG), Schriften
- SVG-Quellen: `graphics/src/svg/*.svg` (27), `graphics/src/icons/*.svg` (42)
- Schriften: `skin.vesper/fonts/NotoSans-{Regular,Medium,SemiBold,Bold}.ttf`, `OFL.txt`, `OFL-Noto.txt`

### Git
- Lokales Repository mit Branch `task/vesper-skin-1`, alle Dateien committet; zusätzlich `dist/vesper-skin.bundle` (Git-Bundle) als transportables Archiv.
- Ein Push zu einem Remote war nicht möglich: in der Laufzeit ist kein Remote und keine GitHub-Berechtigung eingerichtet (GitHub-Service aus). Der Branch kann nach Einrichtung von `[settings:permissions:github]` zu einem eigenen Repository gepusht werden.
