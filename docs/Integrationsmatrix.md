# Integrationsmatrix VESPER 2.0.0

Verifikationsstand: 2026-12-17 (Wege unverändert aus 1.0.0 übernommen, in 2.0.0 um Quellenumschaltung pro Reihe und Layout-Presets ergänzt). Geprüfte Quellen:
- Kodi 21.0-Omega-Quellcode (Tag `21.0-Omega`, xbmc/xbmc): `xbmc/guilib/GUIWindowManager.cpp`, `xbmc/addons/Skin.cpp`,
  `xbmc/guilib/GUIInfoColor.cpp`, `xbmc/guilib/GUIControlFactory.cpp`, `xbmc/settings/SkinSettings.cpp`,
  `xbmc/windows/GUIWindowStartup.cpp`, `xbmc/application/ApplicationSkinHandling.cpp`.
- TheMovieDb Helper `plugin.video.themoviedb.helper` **v6.22.9** (GitHub `master`, Release-Tag v6.22.9 vom
  2026-12-13): `addon.xml`, `resources/tmdbhelper/lib/addon/consts.py` (`ROUTE_NOID`, `ROUTE_TMDBID`),
  `resources/tmdbhelper/lib/items/router.py`, `…/directories/tmdb/lists_standard.py`, `lists_discover.py`,
  `lists_search.py`, `lists_allitems.py`, `…/directories/sync/lists_standard.py`, `lists_provider.py`,
  `resources/settings.xml`, `resources/tmdbhelper/lib/script/method/sync_provider.py`,
  `resources/tmdbhelper/lib/sync/providers/README.md`.
- Trakt-Sync-Modul `script.module.tmdbhelper.sync.trakt` **v1.3.8** (GitHub `main`): `addon.xml`,
  `resources/settings.xml`, `resources/lib/tmdbhelper_sync_trakt/directories/routes.py`,
  `…/directories/lists_favorites.py`, `…/directories/lists_standard.py`.
- TMDb-API (öffentliche Endpunkte, nur zur Parameterprüfung, keine Zugangsdaten im Skin):
  `discover/movie`, `discover/tv`, `watch/providers/movie?watch_region=DE`, `movie/now_playing?region=DE`.

Plugin-Basis: `plugin://plugin.video.themoviedb.helper/?info=<Route>&…`
Alle Reihen liegen in VESPER-Listen mit `<content target="videos" browse="auto" limit="20">`.

## 1. Katalogreihen (TheMovieDb Helper, optional)

| Reihe (DE) | Route `info=` | Verifizierter Pfad / Parameter | Version | Region | Fallback | Teststatus |
|---|---|---|---|---|---|---|
| Im Trend (Filme) | `trending_week` | `ROUTE_NOID['trending_week']` → `ListTrendingWeek`, URL `trending/{tmdb_type}/week`; `&tmdb_type=movie` | 6.x (6.22.9 gepr.) | Land aus Helper-Sprache (`iso_country` = letzte 2 Zeichen der `language`-Einstellung) | Karte „TMDb Helper nicht installiert/deaktiviert“ bzw. „Keine Titel gefunden“ | statisch verifiziert |
| Aktuell im Kino | `now_playing` | `ListInTheatres`, URL `{tmdb_type}/now_playing`; `&tmdb_type=movie` (TMDb `movie/now_playing?region=DE` = 146 Titel am 2026-12-17) | 6.x | wie oben | wie oben | statisch verifiziert |
| Beliebt (Filme) | `popular` | `ListPopular`, `{tmdb_type}/popular`; `&tmdb_type=movie` | 6.x | wie oben | wie oben | statisch verifiziert |
| Highlights (Filme) | `discover` | `ListDiscover` (Parameter werden bis auf `discover_params_to_del` 1:1 an TMDb `discover/{tmdb_type}` durchgereicht; relative Datumswerte `t-N` in `RELATIVE_DATES`): `sort_by=vote_average.desc&vote_count.gte=200&primary_release_date.gte=t-120&primary_release_date.lte=t-1&region=$INFO[Skin.String(vesper_region)]` | 6.x | VESPER-Region (DE/AT/CH) | wie oben | Parameter per TMDb-API geprüft (56 Treffer); statisch verifiziert |
| Im Trend (Serien) | `trending_week` | wie oben, `&tmdb_type=tv` | 6.x | Helper-Sprache | wie oben | statisch verifiziert |
| Laufende Serien | `on_the_air` | `ListCurrentlyAiring`, `{tmdb_type}/on_the_air`; `&tmdb_type=tv` | 6.x | Helper-Sprache | wie oben | statisch verifiziert |
| Highlights (Serien) | `discover` | `sort_by=vote_average.desc&vote_count.gte=80&first_air_date.gte=t-120&first_air_date.lte=t-1` | 6.x | – | wie oben | statisch verifiziert |
| Neu gestartete Serien | `discover` | `sort_by=popularity.desc&first_air_date.gte=t-60&first_air_date.lte=t-1` | 6.x | – | wie oben | Parameter per TMDb-API geprüft (1770 Treffer, DE-DE); statisch verifiziert |
| Alle Anbieter | `watch_providers` | `ListProviders` → `query_database.get_watch_providers(tmdb_type, iso_country, allowlist_only=True)`; `&tmdb_type=movie`. Jeder Eintrag trägt selbst `info=discover&tmdb_type=…&with_watch_providers=<id>&watch_region=<Land>&with_id=True` | 6.x | Helper-Sprache (`iso_country`) | Anbieterhinweis „Titel bei diesem Anbieter“ | statisch verifiziert |
| Aktuelle Titel bei <Anbieter> | `discover` | `&tmdb_type=movie&with_watch_providers=<id>&watch_region=<vesper_region>&with_watch_monetization_types=flatrate&sort_by=popularity.desc&with_id=True&region=<vesper_region>` | 6.x | VESPER-Region | blendet sich ohne gewählten Anbieter aus | Provider-IDs DE am 2026-12-17 per `watch/providers/movie?watch_region=DE` geprüft: Netflix **8**, Amazon Prime Video **9**, Disney Plus **337**, Apple TV+ **350**; Parameter per TMDb-API geprüft (5830 Treffer) |
| Leihe & Kauf bei <Anbieter> | `discover` | wie oben mit `with_watch_monetization_types=rent|buy` | 6.x | VESPER-Region | wie oben | TMDb-API geprüft (`rent` allein 37 Treffer, `rent|buy` 853 bei Netflix); nur in Dichte „Kompakt“ sichtbar |
| Suche Filme | `search` | `ListSearch` → `search/{tmdb_type}`; `&tmdb_type=movie`; ohne `query` öffnet Helper seinen Eingabedialog (`Dialog().input`) | 6.x | – | wie oben | statisch verifiziert |
| Suche Serien | `search` | dito, `&tmdb_type=tv` | 6.x | – | wie oben | statisch verifiziert |
| Suche beides | `dir_multisearch` | `ListMultiSearchDir` (Suchverlauf für `movie, tv, person, both, collection, company, keyword`) | 6.x | – | wie oben | statisch verifiziert |
| Einstellungen öffnen | – | `Addon.OpenSettings(plugin.video.themoviedb.helper)` (Builtin) | Kodi 21 | – | – | statisch verifiziert |

**„Neu im Streaming“:** TMDb liefert kein belastbares „Aufnahmedatum“ je Titel/Anbieter. Die Spezifikation
erlaubt dafür eine korrekt benannte Ersatzreihe – umgesetzt als **„Aktuelle Titel bei <Anbieter>“**
(Sortierung: `popularity.desc`, Abo/flatrate), ausdrücklich ohne Datumsversprechen. Abo, Leihe und Kauf
werden über `with_watch_monetization_types` getrennt (Abo-Reihe und Leihe-&-Kauf-Reihe).

## 2. Persönliche Reihen (Trakt über TMDb Helper Sync-Provider)

Trakt ist in TMDb Helper **6.22.9** ein eigenes Sync-Provider-Add-on (`script.module.tmdbhelper.sync.trakt`,
Katalog-Eintrag `PROVIDERS['script.module.tmdbhelper.sync.trakt']`, `provider_id: trakt`, Capabilities
`watched, watchlist, collection, scrobbling, lists, ratings, monitor_lists, imdb_top250, list_actions`).

| Zweck | Verifizierter Weg / Parameter | Voraussetzung | Fallback ohne Trakt | Teststatus |
|---|---|---|---|---|
| Erststart-Dialog | Eigener Skin-Dialog (ID 1106), Buttons **Trakt verbinden** / **Später**; Merker `Skin.SetBool(vesper_trakt_dismissed)` | – | Dialog erscheint nur ohne gesetzten Merker (`!Skin.HasSetting(vesper_trakt_dismissed)`) | in Kodi 21.3 gesehen (Dialog gerendert), „Später“ → Merker in `userdata/addon_data/skin.vesper/settings.xml` gespeichert, kein erneuter Dialog |
| Einrichtung öffnen | `RunScript(plugin.video.themoviedb.helper,open_sync_provider_settings,addon_id=script.module.tmdbhelper.sync.trakt)` → `SyncProviderInstall(addon_id).install()` + `Addon(provider_id).openSettings()` (Quellcode `script/method/sync_provider.py`; identisch zu TMDb Helpers eigenem `settings.xml`-Eintrag `trakt_settings`) | TMDb Helper ≥ 6.20.5 | Ohne Helper: `InstallAddon(plugin.video.themoviedb.helper)` | statisch verifiziert (Quellcode) |
| Anmeldung / Abmeldung | im Trakt-Modul: `RunScript(script.module.tmdbhelper.sync.trakt,action=authenticate)` bzw. `action=revoke` (Modul-`settings.xml`); Token liegt im Modul-Setting `token` | Trakt-Modul installiert | – | statisch verifiziert; nicht live angemeldet |
| Status-Signal | `Window(Home).Property(TMDbHelper.SyncActions.IsAvailable)` == „True“, wenn ein autorisierter, ausgewählter Provider Aktionen liefert (dokumentiert in `sync/providers/README.md`, Abschnitt „Sync actions availability“; Aktualisierung beim Start, alle 10 Minuten und bei Auswahlwechsel in TMDb Helper) | Sync-Auswahl in TMDb Helper | Property leer → persönliche Reihen ausgeblendet | statisch verifiziert; Eigenschaft bei nicht verbundenem Testsystem leer |
| Weiter ansehen (Serien) | `info=sync_inprogress&tmdb_type=tv` → `ListInProgress`, `sync_type=inprogress` (Liste der angefangenen Serien mit `sync_upnext`-Sprung) | Provider `watched`/`watchlist`-Auswahl in TMDb Helper | Lokale Reihe `library://video/tvshows/inprogressshows.xml` | statisch verifiziert |
| Weiter ansehen (Filme) | `info=sync_inprogress&tmdb_type=movie` (gleiche Route) | wie oben | lokale Bibliothek | statisch verifiziert |
| Nächste Episoden | `info=sync_nextepisodes&tmdb_type=tv` → `ListNextEpisodes`, `sync_type=nextup`, `item_type=episode` | watched-Provider | lokale Reihe `library://video/tvshows/recentlyaddedepisodes.xml` | statisch verifiziert |
| Meine Watchlist (Filme/Serien) | `info=sync_watchlist&tmdb_type=movie` / `tv` → `ListWatchlist`, `sync_type=watchlist` | watchlist-Provider | lokale Bibliothek | statisch verifiziert |
| Zuletzt gesehen (Verlauf) | `info=sync_history&tmdb_type=movie` / `tv` → `ListHistory`, `sync_type=watched`, `sort_by=watched`, absteigend (Verlauf, keine Fortsetzungsreihe) | watched-Provider | lokale Bibliothek | statisch verifiziert |
| Favoriten | `info=trakt_favorites&tmdb_type=movie` / `tv` → Trakt-Modul-Route `LIST_ROUTES['trakt_favorites']` → `ListFavorites`, `sync_type=favorites`, prüft `trakt_api.authenticator.is_authorized` | Trakt-Modul + Autorisation | – | statisch verifiziert |
| Empfehlungen | `info=trakt_recommendations&tmdb_type=movie` / `tv` → `ListTraktRecommendations` (`trakt_authorization=True`, `request_url=recommendations/{trakt_type}s`) | Trakt-Modul + Autorisation | – | statisch verifiziert |

Semantische Trennung: `Weiter ansehen` (Sync-Typ `inprogress`, echte Fortsetzungspunkte inkl.
`ListItem.PercentPlayed`-Balken), `Zuletzt gesehen` (`watched`-Historie), `Watchlist` (`watchlist`),
`Favoriten` (`favorites`), `Empfehlungen` (`recommendations`), `Nächste Episoden` (`nextup`) sind getrennte
Reihen mit getrennten Routen; es wird nichts umetikettiert. Allgemeine Trends (Im Trend/Beliebt) stehen
nie unter einer „Empfehlungen“-Überschrift. Private Daten werden nicht im Skin zwischengespeichert;
jede Reihe liest bei jedem Öffnen aus TMDb Helper/Modul. Kein alter Cache wird für ein anderes Konto
sichtbar, weil der Skin keinen eigenen Cache besitzt.

## 3. Ohne Erweiterungen nutzbare Quellen (Kodi-Bordmittel)

| Reihe | Pfad | Verifiziert | Anmerkung |
|---|---|---|---|
| Lokale Bibliothek – Weiterschauen | `library://video/tvshows/inprogressshows.xml` | Knoten existiert in Kodi 21 (`system/library/video/tvshows/inprogressshows.xml`) | Standard-Knoten, kein Add-on nötig |
| Lokale Bibliothek – Zuletzt hinzugefügt | `library://video/movies/recentlyaddedmovies.xml` | Knoten existiert in Kodi 21 | – |
| Lokale Bibliothek – Neue Episoden | `library://video/tvshows/recentlyaddedepisodes.xml` | Knoten existiert in Kodi 21 | – |

## 4. Nicht verwendet / nicht erfunden

- Keine eigenen TMDb-API-Schlüssel, keine Trakt-Client-ID, kein Token-Feld im Skin, keine Logs mit
  Zugangsdaten.
- Keine Provider-Logos im Skin (nur Namen als Text bzw. TMDb-Daten im `watch_providers`-Ordner);
  Anbieternamen werden als Text gezeigt.
- Keine Wiedergabe-URLs, keine Stream-Quellen, kein DRM-Umgehen.
- Keine Paketnamen/Parameter, die nicht in obigen Quellen belegt sind; nicht unterstützte
  Kombinationen (z. B. „Neu im Streaming“ mit Aufnahmedatum) erscheinen nicht als Reihe.

## 5. Quellen pro Reihe und Presets (2.0.0)

Die Katalogreihen in `skin.vesper/xml/Variables.xml` (`RowContent_<reihe>`) wählen ihre Route aus
den in Abschnitt 1 verifizierten TMDb-Helper-Pfaden. Die Einstellung *Quellen* (Skin-String
`vesper_src_<reihe>`) speichert nur einen Schlüssel; es werden keine neuen Routen, Parameter,
Settings-IDs oder Sortierungen erfunden:

| Reihe (Schlüssel) | Wählbare Quellen (Schlüssel → Route `info=`) | Standard |
|---|---|---|
| `trend_movies` | `trend` → `trending_week&tmdb_type=movie`; `cinema` → `now_playing&tmdb_type=movie`; `popular` → `popular&tmdb_type=movie`; `highlights` → `discover&tmdb_type=movie&sort_by=vote_average.desc&vote_count.gte=200&primary_release_date.gte=t-120&primary_release_date.lte=t-1&region=<vesper_region>` | `trend` (Im Trend) |
| `cinema` | dieselben vier Filmrouten | `cinema` (Aktuell im Kino) |
| `popular_movies` | dieselben vier Filmrouten | `popular` (Beliebt) |
| `highlights_movies` | dieselben vier Filmrouten | `highlights` (Highlights) |
| `trend_shows` | `trend` → `trending_week&tmdb_type=tv`; `airing` → `on_the_air&tmdb_type=tv`; `highlights` → `discover&tmdb_type=tv&sort_by=vote_average.desc&vote_count.gte=80&first_air_date.gte=t-120&first_air_date.lte=t-1`; `new` → `discover&tmdb_type=tv&sort_by=popularity.desc&first_air_date.gte=t-60&first_air_date.lte=t-1` | `trend` (Im Trend) |
| `airing_shows` | dieselben vier Serienrouten | `airing` (Laufende Serien) |
| `highlights_shows` | dieselben vier Serienrouten | `highlights` (Highlights) |
| `new_shows` | dieselben vier Serienrouten | `new` (Neu gestartete Serien) |

Unveränderte Bereiche aus 1.0.0: TMDb-Helper-Pfade und -Parameter (Abschnitt 1), Trakt-Sync-Wege
(Abschnitt 2), lokale Bibliotheks-Fallback-Reihen (Abschnitt 3), Provider-IDs DE 8/9/337/350,
Region DE/AT/CH, Suche (Filme/Serien/Beides) und der Trakt-Erststart-Dialog (Fenster 1106). Die
Layout-Presets (Netflix, Kino, Kompakt, Nur Poster, Hero + Poster) setzen ausschließlich die
dokumentierten Skin-Einstellungen (`vesper_profile`, `vesper_layoutmode`, `vesper_density`,
`vesper_cardformat`, `vesper_rowcount`, `vesper_bgintensity`, `vesper_accent`,
`vesper_colorstyle`, `vesper_noanim`) und ändern keine Katalogwege.
