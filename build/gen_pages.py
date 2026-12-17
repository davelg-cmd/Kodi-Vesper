#!/usr/bin/env python3
"""Generates the VESPER page windows (Home, Filme, Serien, Anbieter, Meine Liste).

VESPER 2.0 layout engine:
  * two layout modes: hero (default, Netflix-style hero + rows) and rows
  * three densities (compact, normal, wide) and two card formats (landscape, poster)
  * row order variants per page
  * row count caps (settings, graphics profile Leicht max. 2 active remote rows)
  * per-row sources via $VAR[RowContent_<row>] (see Variables.xml)

Rows outside the active profile/density/format branch are never instantiated, so
the Light profile holds at most two remote row containers per page. Run:
python3 build/gen_pages.py
"""
from pathlib import Path
from xml.sax.saxutils import escape as _esc


def esc(v):
    return _esc(str(v), {'"': "&quot;"})


ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "skin.vesper" / "xml"

HELPER = "System.AddonIsEnabled(plugin.video.themoviedb.helper)"
TRAKT = "!String.IsEmpty(Window(Home).Property(TMDbHelper.SyncActions.IsAvailable))"
NOTRAKT = "String.IsEmpty(Window(Home).Property(TMDbHelper.SyncActions.IsAvailable))"
LEICHT = "String.IsEqual(Skin.String(vesper_profile),leicht) | String.IsEmpty(Skin.String(vesper_profile))"
NOTLEICHT = "!String.IsEqual(Skin.String(vesper_profile),leicht) + !String.IsEmpty(Skin.String(vesper_profile))"
REGPARAM = "$INFO[Skin.String(vesper_region)]"

H = "plugin://plugin.video.themoviedb.helper/?info="

# Row catalogue. Catalogue rows reference their selectable source through a
# variable so Settings -> Quellen can switch the verified TMDb Helper route.
ROWS = {
    "trend_movies": dict(label="$LOCALIZE[31117]", content="$VAR[RowContent_trend_movies]"),
    "cinema": dict(label="$LOCALIZE[31118]", content="$VAR[RowContent_cinema]"),
    "popular_movies": dict(label="$LOCALIZE[31119]", content="$VAR[RowContent_popular_movies]"),
    "highlights_movies": dict(label="$LOCALIZE[31120]", content="$VAR[RowContent_highlights_movies]"),
    "trend_shows": dict(label="$LOCALIZE[31117]", content="$VAR[RowContent_trend_shows]"),
    "airing_shows": dict(label="$LOCALIZE[31122]", content="$VAR[RowContent_airing_shows]"),
    "highlights_shows": dict(label="$LOCALIZE[31120]", content="$VAR[RowContent_highlights_shows]"),
    "new_shows": dict(label="$LOCALIZE[31123]", content="$VAR[RowContent_new_shows]"),
    "provider_dir": dict(label="$LOCALIZE[31164]", content=H + "watch_providers&tmdb_type=movie", kind="provider"),
    "provider1": dict(
        label="$LOCALIZE[31121] $VAR[Provider1Label]",
        content=H + "discover&tmdb_type=movie&with_watch_providers=$INFO[Skin.String(vesper_provider1_id)]&watch_region=" + REGPARAM + "&with_watch_monetization_types=flatrate&sort_by=popularity.desc&with_id=True&region=" + REGPARAM,
        cond="!String.IsEmpty(Skin.String(vesper_provider1_id))",
    ),
    "provider1_buy": dict(
        label="$LOCALIZE[31383] $VAR[Provider1Label]",
        content=H + "discover&tmdb_type=movie&with_watch_providers=$INFO[Skin.String(vesper_provider1_id)]&watch_region=" + REGPARAM + "&with_watch_monetization_types=rent|buy&sort_by=popularity.desc&with_id=True&region=" + REGPARAM,
        cond="!String.IsEmpty(Skin.String(vesper_provider1_id))",
    ),
    "provider2": dict(
        label="$LOCALIZE[31121] $VAR[Provider2Label]",
        content=H + "discover&tmdb_type=movie&with_watch_providers=$INFO[Skin.String(vesper_provider2_id)]&watch_region=" + REGPARAM + "&with_watch_monetization_types=flatrate&sort_by=popularity.desc&with_id=True&region=" + REGPARAM,
        cond="!String.IsEmpty(Skin.String(vesper_provider2_id))",
    ),
    # personal rows (Trakt through TMDb Helper sync providers)
    "continue_tv": dict(label="$LOCALIZE[31111]", content=H + "sync_inprogress&tmdb_type=tv", kind="landscape", trakt=True),
    "continue_movie": dict(label="$LOCALIZE[31111] – $LOCALIZE[31101]", content=H + "sync_inprogress&tmdb_type=movie", kind="landscape", trakt=True),
    "nextepisodes": dict(label="$LOCALIZE[31116]", content=H + "sync_nextepisodes&tmdb_type=tv", kind="landscape", trakt=True),
    "watchlist_movie": dict(label="$LOCALIZE[31113] – $LOCALIZE[31101]", content=H + "sync_watchlist&tmdb_type=movie", trakt=True),
    "watchlist_tv": dict(label="$LOCALIZE[31113] – $LOCALIZE[31102]", content=H + "sync_watchlist&tmdb_type=tv", trakt=True),
    "history_movie": dict(label="$LOCALIZE[31112] – $LOCALIZE[31101]", content=H + "sync_history&tmdb_type=movie", trakt=True),
    "history_tv": dict(label="$LOCALIZE[31112] – $LOCALIZE[31102]", content=H + "sync_history&tmdb_type=tv", trakt=True),
    "favorites_movie": dict(label="$LOCALIZE[31114] – $LOCALIZE[31101]", content=H + "trakt_favorites&tmdb_type=movie", trakt=True),
    "favorites_tv": dict(label="$LOCALIZE[31114] – $LOCALIZE[31102]", content=H + "trakt_favorites&tmdb_type=tv", trakt=True),
    "recommendations_movie": dict(label="$LOCALIZE[31115] – $LOCALIZE[31101]", content=H + "trakt_recommendations&tmdb_type=movie", trakt=True),
    "recommendations_tv": dict(label="$LOCALIZE[31115] – $LOCALIZE[31102]", content=H + "trakt_recommendations&tmdb_type=tv", trakt=True),
    # local library fallback rows (no Trakt required)
    "local_inprogress": dict(label="$LOCALIZE[31375]", content="library://video/tvshows/inprogressshows.xml", kind="landscape", nohelper=True),
    "local_recent": dict(label="$LOCALIZE[31376]", content="library://video/movies/recentlyaddedmovies.xml", kind="poster", nohelper=True),
    "local_episodes": dict(label="$LOCALIZE[31377]", content="library://video/tvshows/recentlyaddedepisodes.xml", kind="landscape", nohelper=True),
}

# Geometry per layout mode + density. Card tuples: (width, height, title height, title font).
GEO = {
    ("hero", "compact"): dict(
        max_rows=3, tops=[470, 668, 866], header_offset=30,
        poster=(88, 132, 28, "vesper_tiny"), landscape=(176, 99, 28, "vesper_small"),
        provider=(176, 99, 28, "vesper_small"),
    ),
    ("hero", "normal"): dict(
        max_rows=2, tops=[520, 790], header_offset=32,
        poster=(124, 186, 44, "vesper_small"), landscape=(272, 153, 40, "vesper_small"),
        provider=(272, 153, 40, "vesper_small"),
    ),
    ("hero", "wide"): dict(
        max_rows=2, tops=[480, 770], header_offset=36,
        poster=(150, 225, 40, "vesper_small"), landscape=(320, 180, 42, "vesper_small"),
        provider=(320, 180, 42, "vesper_small"),
    ),
    ("rows", "compact"): dict(
        max_rows=4, tops=[136, 340, 544, 748], header_offset=30,
        poster=(90, 135, 26, "vesper_tiny"), landscape=(160, 90, 26, "vesper_tiny"),
        provider=(160, 90, 26, "vesper_tiny"),
    ),
    ("rows", "normal"): dict(
        max_rows=3, tops=[136, 424, 712], header_offset=32,
        poster=(124, 186, 48, "vesper_small"), landscape=(272, 153, 40, "vesper_small"),
        provider=(272, 153, 40, "vesper_small"),
    ),
    ("rows", "wide"): dict(
        max_rows=2, tops=[136, 556], header_offset=36,
        poster=(190, 285, 46, "vesper_small"), landscape=(384, 216, 44, "vesper_small"),
        provider=(384, 216, 44, "vesper_small"),
    ),
}

# Row order variants per page (Settings -> Reihen -> Reihenfolge).
ORDERS = {
    "home": {
        "standard": dict(
            trakt=["continue_tv", "trend_movies", "cinema", "highlights_movies"],
            notrakt=["trend_movies", "cinema", "highlights_movies", "popular_movies"],
        ),
        "cinema_first": dict(
            trakt=["continue_tv", "cinema", "trend_movies", "highlights_movies"],
            notrakt=["cinema", "trend_movies", "highlights_movies", "popular_movies"],
        ),
    },
    "movies": {
        "standard": ["cinema", "trend_movies", "highlights_movies", "popular_movies"],
        "trend_first": ["trend_movies", "cinema", "popular_movies", "highlights_movies"],
        "popular_first": ["popular_movies", "cinema", "trend_movies", "highlights_movies"],
    },
    "shows": {
        "standard": ["trend_shows", "airing_shows", "highlights_shows", "new_shows"],
        "airing_first": ["airing_shows", "trend_shows", "new_shows", "highlights_shows"],
        "new_first": ["new_shows", "trend_shows", "airing_shows", "highlights_shows"],
    },
    "providers": {
        "standard": ["provider_dir", "provider1", "provider2", "provider1_buy"],
        "mine_first": ["provider1", "provider2", "provider1_buy", "provider_dir"],
    },
}

LAYOUT_COND = {
    "hero": "!String.IsEqual(Skin.String(vesper_layoutmode),rows)",
    "rows": "String.IsEqual(Skin.String(vesper_layoutmode),rows)",
}
FORMAT_COND = {
    "landscape": "!String.IsEqual(Skin.String(vesper_cardformat),poster)",
    "poster": "String.IsEqual(Skin.String(vesper_cardformat),poster)",
}
DENSITY_COND = {
    "compact": "String.IsEqual(Skin.String(vesper_density),compact)",
    "normal": "!String.IsEqual(Skin.String(vesper_density),compact) + !String.IsEqual(Skin.String(vesper_density),wide)",
    "wide": "String.IsEqual(Skin.String(vesper_density),wide)",
}

DECKS = {}


def _register(name, body):
    DECKS[name] = body
    return name


def slot_caps(slot):
    """Row-count and Light profile caps for a zero-based row slot."""
    parts = []
    if slot >= 2:
        parts.append("!$EXP[vesper_leicht]")
    if slot == 2:
        parts.append("!String.IsEqual(Skin.String(vesper_rowcount),2)")
    if slot == 3:
        parts.append("!String.IsEqual(Skin.String(vesper_rowcount),2)")
        parts.append("!String.IsEqual(Skin.String(vesper_rowcount),3)")
    return parts


def row_xml(slot, geom, key, cond_parts, fmt):
    row = ROWS[key]
    top = geom["tops"][slot]
    kind = row.get("kind", "poster")
    if fmt == "landscape" and kind == "poster":
        kind = "landscape"
    cw, ch, th, tf = geom[kind]
    inc = {"landscape": "VesperRowLandscape", "provider": "VesperRowProviders", "poster": "VesperRowPoster"}[kind]
    rid = 51 + slot
    list_top = top + geom["header_offset"]
    list_h = ch + 8 + th
    conds = [f"!Skin.HasSetting(vesper_hide_{key})"]
    if not row.get("nohelper"):
        conds.append(HELPER)
    if row.get("trakt"):
        conds.append(TRAKT)
    if row.get("cond"):
        conds.append(row["cond"])
    conds.extend(slot_caps(slot))
    conds.extend(cond_parts)
    onup = "noop" if slot == 0 else str(rid - 1)
    ondown = str(rid + 1) if slot + 1 < geom["max_rows"] else "noop"
    return dict(inc=inc, rid=rid, top=top, list_top=list_top, list_h=list_h, card_w=cw, card_h=ch,
                title_h=th, title_font=tf, key=key, label=row["label"], content=row["content"],
                cond=" + ".join(conds), onup=onup, ondown=ondown)


def render_row(r):
    return f'''\t\t\t<include content="{r['inc']}" condition="{esc(r['cond'])}">
\t\t\t\t<param name="id" value="{esc(r['rid'])}"/>
\t\t\t\t<param name="top" value="{esc(r['top'])}"/>
\t\t\t\t<param name="list_top" value="{esc(r['list_top'])}"/>
\t\t\t\t<param name="list_h" value="{esc(r['list_h'])}"/>
\t\t\t\t<param name="card_w" value="{esc(r['card_w'])}"/>
\t\t\t\t<param name="card_h" value="{esc(r['card_h'])}"/>
\t\t\t\t<param name="title_h" value="{esc(r['title_h'])}"/>
\t\t\t\t<param name="title_font" value="{esc(r['title_font'])}"/>
\t\t\t\t<param name="key" value="{esc(r['key'])}"/>
\t\t\t\t<param name="label" value="{esc(r['label'])}"/>
\t\t\t\t<param name="content" value="{esc(r['content'])}"/>
\t\t\t\t<param name="onup" value="{esc(r['onup'])}"/>
\t\t\t\t<param name="ondown" value="{esc(r['ondown'])}"/>
\t\t\t</include>
'''


def order_conds(page, okey):
    if okey == "standard":
        return [f"!String.IsEqual(Skin.String(vesper_order_{page}),{k})"
                for k in ORDERS[page] if k != "standard"]
    return [f"String.IsEqual(Skin.String(vesper_order_{page}),{okey})"]


def deck_conditions(lmode, density, fmt, page, okey):
    return [LAYOUT_COND[lmode], DENSITY_COND[density], FORMAT_COND[fmt]] + order_conds(page, okey)


def render_deck(page, lmode, density, fmt, okey):
    geom = GEO[(lmode, density)]
    orders = ORDERS[page][okey]
    lines = []
    for slot in range(geom["max_rows"]):
        if page == "home":
            for seq, tcond in ((orders["trakt"], TRAKT), (orders["notrakt"], NOTRAKT)):
                key = seq[slot]
                r = row_xml(slot, geom, key, [tcond], fmt)
                lines.append(render_row(r))
        else:
            key = orders[slot]
            r = row_xml(slot, geom, key, [], fmt)
            lines.append(render_row(r))
    return "".join(lines)


def build_page_decks(page):
    refs = []
    for lmode in ("hero", "rows"):
        for density in ("compact", "normal", "wide"):
            for fmt in ("landscape", "poster"):
                for okey in ORDERS[page]:
                    body = render_deck(page, lmode, density, fmt, okey)
                    name = _register(f"VesperDeck_{page}_{lmode}_{density}_{fmt}_{okey}", body)
                    cond = " + ".join(deck_conditions(lmode, density, fmt, page, okey))
                    refs.append(f'\t\t<include condition="{esc(cond)}">{name}</include>\n')
    return "".join(refs)


def page_window(wid, body="", onload="", hero=True):
    wtype = ' type="home"' if wid == "home" else ""
    idattr = "" if wid == "home" else ' id="%s"' % wid
    hero_inc = ('\t\t<include condition="!String.IsEqual(Skin.String(vesper_layoutmode),rows)">VesperHero</include>\n'
                if hero else "")
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<window{wtype}{idattr}>
\t<defaultcontrol>9000</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
{onload}\t<controls>
\t\t<include>VesperBackdrop</include>
\t\t<include content="VesperRail">
\t\t\t<param name="onright" value="51"/>
\t\t</include>
\t\t<include>VesperHeader</include>
{hero_inc}{body}\t</controls>
</window>
'''


HOME_ONLOAD = (
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_profile))">Skin.SetString(vesper_profile,leicht)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_accent))">Skin.SetString(vesper_accent,cyan)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_colorstyle))">Skin.SetString(vesper_colorstyle,neon)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_layoutmode))">Skin.SetString(vesper_layoutmode,hero)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_density))">Skin.SetString(vesper_density,normal)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_region))">Skin.SetString(vesper_region,DE)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_bgintensity))">Skin.SetString(vesper_bgintensity,medium)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_cardformat))">Skin.SetString(vesper_cardformat,landscape)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_mylist_page))">Skin.SetString(vesper_mylist_page,1)</onload>\n'
    '\t<onload condition="!Skin.HasSetting(vesper_trakt_dismissed)"><!-- Trakt setup is optional and is opened from Settings > Accounts, never as a blocking startup dialog. -->\n'
)


def write_home():
    body = build_page_decks("home") + "\t\t<include>HelperMissingCard</include>\n"
    XML.joinpath("Home.xml").write_text(page_window("home", body=body, onload=HOME_ONLOAD), encoding="utf-8")


def write_simple_page(wid, page):
    body = build_page_decks(page) + "\t\t<include>HelperMissingCard</include>\n"
    XML.joinpath(f"Custom_{wid}_Vesper{page.capitalize()}.xml").write_text(page_window(wid, body=body), encoding="utf-8")


def write_providers():
    wid = 1102
    body = build_page_decks("providers") + "\t\t<include>HelperMissingCard</include>\n"
    body += '''\t\t<control type="label">
\t\t\t<left>396</left>
\t\t\t<top>174</top>
\t\t\t<width>1100</width>
\t\t\t<height>34</height>
\t\t\t<font>vesper_small</font>
\t\t\t<textcolor>$VAR[ColorMute]</textcolor>
\t\t\t<label>$LOCALIZE[31165]</label>
\t\t\t<visible>String.IsEmpty(Skin.String(vesper_provider1_id)) + System.AddonIsEnabled(plugin.video.themoviedb.helper)</visible>
\t\t</control>
'''
    XML.joinpath(f"Custom_{wid}_VesperProviders.xml").write_text(page_window(wid, body=body), encoding="utf-8")


MYLIST_TABS = '''\t\t<control type="grouplist" id="7800">
\t\t\t<left>360</left>
\t\t\t<top>126</top>
\t\t\t<width>1484</width>
\t\t\t<height>80</height>
\t\t\t<orientation>horizontal</orientation>
\t\t\t<itemgap>12</itemgap>
\t\t\t<control type="button" id="7801">
\t\t\t\t<width>220</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31111]</label>
\t\t\t\t<onclick>Skin.SetString(vesper_mylist_page,1)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="7802">
\t\t\t\t<width>220</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31112]</label>
\t\t\t\t<onclick>Skin.SetString(vesper_mylist_page,2)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="7803">
\t\t\t\t<width>220</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31115]</label>
\t\t\t\t<onclick>Skin.SetString(vesper_mylist_page,3)</onclick>
\t\t\t</control>
\t\t</control>
'''

TRAKT_HINT = '''\t\t<control type="group" id="7810">
\t\t\t<left>360</left>
\t\t\t<top>220</top>
\t\t\t<width>1200</width>
\t\t\t<height>150</height>
\t\t\t<visible>$EXP[vesper_nottrakt] + System.AddonIsEnabled(plugin.video.themoviedb.helper)</visible>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>150</height>
\t\t\t\t<texture border="24">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>30</left>
\t\t\t\t<top>22</top>
\t\t\t\t<width>760</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<label>$LOCALIZE[31170]</label>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>30</left>
\t\t\t\t<top>76</top>
\t\t\t\t<width>780</width>
\t\t\t\t<height>60</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>$VAR[ColorDim]</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31172]</label>
\t\t\t</control>
\t\t\t<control type="button" id="7811">
\t\t\t\t<left>860</left>
\t\t\t\t<top>44</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31170]</label>
\t\t\t\t<onclick>Skin.SetBool(vesper_trakt_dismissed)</onclick>
\t\t\t\t<onclick>RunScript(plugin.video.themoviedb.helper,open_sync_provider_settings,addon_id=script.module.tmdbhelper.sync.trakt)</onclick>
\t\t\t</control>
\t\t</control>
'''

MYLIST_ONLOAD = (
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_mylist_page))">Skin.SetString(vesper_mylist_page,1)</onload>\n'
)

MYLIST_PAGES = {
    1: [["continue_tv", "continue_movie", "watchlist_movie", "watchlist_tv"],
        ["local_inprogress", "local_recent", "local_episodes", None]],
    2: [["history_movie", "history_tv", "favorites_movie", "favorites_tv"],
        ["local_recent", "local_episodes", None, None]],
    3: [["nextepisodes", "recommendations_movie", "recommendations_tv", None],
        ["local_inprogress", "local_recent", None, None]],
}


def mylist_deck(density):
    geom = GEO[("rows", density)]
    lines = []
    for pg in (1, 2, 3):
        if pg == 1:
            pcond = '!String.IsEqual(Skin.String(vesper_mylist_page),2) + !String.IsEqual(Skin.String(vesper_mylist_page),3)'
        else:
            pcond = f'String.IsEqual(Skin.String(vesper_mylist_page),{pg})'
        for variant, seq, tcond in (("trakt", MYLIST_PAGES[pg][0], TRAKT), ("local", MYLIST_PAGES[pg][1], NOTRAKT)):
            for slot in range(min(geom["max_rows"], len(seq))):
                key = seq[slot]
                if key is None:
                    continue
                r = row_xml(slot, geom, key, [pcond, tcond], "poster")
                r["top"] += 60
                r["list_top"] += 60
                lines.append(render_row(r))
    return "".join(lines)


def write_mylist():
    body = []
    body.append('\t\t<!-- tabs: Fortsetzen / Verlauf / Entdecken -->\n')
    body.append(MYLIST_TABS)
    refs = []
    for density in ("compact", "normal", "wide"):
        name = _register(f"VesperDeck_mylist_{density}", mylist_deck(density))
        refs.append(f'\t\t<include condition="{esc(DENSITY_COND[density])}">{name}</include>\n')
    body.append("".join(refs))
    body.append('\t\t<include>HelperMissingCard</include>\n')
    body.append(TRAKT_HINT)
    win = page_window("1103", body="", onload=MYLIST_ONLOAD, hero=False)
    win = win.replace("\t</controls>", "".join(body) + "\t</controls>")
    XML.joinpath("Custom_1103_VesperMylist.xml").write_text(win, encoding="utf-8")


def main():
    XML.mkdir(parents=True, exist_ok=True)
    write_home()
    write_simple_page(1100, "movies")
    write_simple_page(1101, "shows")
    write_providers()
    write_mylist()
    rows = ['<?xml version="1.0" encoding="UTF-8"?>\n<includes>\n']
    rows.append('\t<!-- Generated by build/gen_pages.py: one named include per page/layout/density/card-format/order deck -->\n')
    for name, body in DECKS.items():
        rows.append(f'\t<include name="{name}">\n{body}\t</include>\n')
    rows.append('</includes>\n')
    XML.joinpath("Includes_Rows.xml").write_text("".join(rows), encoding="utf-8")
    print(f"pages written ({len(DECKS)} decks)")


if __name__ == "__main__":
    main()
