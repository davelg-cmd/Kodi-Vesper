#!/usr/bin/env python3
"""Generates the VESPER page windows (Home, Filme, Serien, Anbieter, Meine Liste).

The decks are emitted per graphics profile / density so that rows that are not
part of the active profile are not instantiated at all (no hidden-but-loaded
remote rows). Run: python3 build/gen_pages.py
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
NOTLEICHT = "!String.IsEqual(Skin.String(vesper_profile),leicht)"
COMPACT = NOTLEICHT + " + String.IsEqual(Skin.String(vesper_density),compact)"
NORMAL = NOTLEICHT + " + !String.IsEqual(Skin.String(vesper_density),compact) + !String.IsEqual(Skin.String(vesper_density),wide)"
WIDE = NOTLEICHT + " + String.IsEqual(Skin.String(vesper_density),wide)"
REGPARAM = "$INFO[Skin.String(vesper_region)]"

H = "plugin://plugin.video.themoviedb.helper/?info="

ROWS = {
    # catalogue rows (TheMovieDb Helper)
    "trend_movies": dict(label="$LOCALIZE[31117]", content=H + "trending_week&tmdb_type=movie"),
    "cinema": dict(label="$LOCALIZE[31118]", content=H + "now_playing&tmdb_type=movie"),
    "popular_movies": dict(label="$LOCALIZE[31119]", content=H + "popular&tmdb_type=movie"),
    "highlights_movies": dict(
        label="$LOCALIZE[31120]",
        content=H + "discover&tmdb_type=movie&sort_by=vote_average.desc&vote_count.gte=200&primary_release_date.gte=t-120&primary_release_date.lte=t-1&region=" + REGPARAM,
    ),
    "trend_shows": dict(label="$LOCALIZE[31117]", content=H + "trending_week&tmdb_type=tv"),
    "airing_shows": dict(label="$LOCALIZE[31122]", content=H + "on_the_air&tmdb_type=tv"),
    "highlights_shows": dict(
        label="$LOCALIZE[31120]",
        content=H + "discover&tmdb_type=tv&sort_by=vote_average.desc&vote_count.gte=80&first_air_date.gte=t-120&first_air_date.lte=t-1",
    ),
    "new_shows": dict(
        label="$LOCALIZE[31123]",
        content=H + "discover&tmdb_type=tv&sort_by=popularity.desc&first_air_date.gte=t-60&first_air_date.lte=t-1",
    ),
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

# geometry per density: tops, poster(title_w etc), landscape, provider
GEO = {
    "leicht": dict(tops=[136, 556], pitch=420, poster=(150, 225, 52, "vesper_small"), landscape=(280, 158, 46, "vesper_small"), provider=(280, 158, 46, "vesper_small")),
    "compact": dict(tops=[136, 340, 544, 748], pitch=204, poster=(90, 135, 26, "vesper_tiny"), landscape=(160, 90, 26, "vesper_tiny"), provider=(160, 90, 26, "vesper_tiny")),
    "normal": dict(tops=[136, 424, 712], pitch=288, poster=(124, 186, 48, "vesper_small"), landscape=(224, 126, 48, "vesper_small"), provider=(224, 126, 48, "vesper_small")),
    "wide": dict(tops=[136, 556], pitch=420, poster=(190, 285, 46, "vesper_small"), landscape=(336, 189, 46, "vesper_small"), provider=(336, 189, 46, "vesper_small")),
}
HEADER_OFFSET = {"leicht": 36, "compact": 30, "normal": 32, "wide": 36}


def row_xml(slot, density, key, cond_parts, force_kind=None):
    row = ROWS[key]
    geo = GEO[density]
    top = geo["tops"][slot]
    kind = force_kind or row.get("kind", "poster")
    if kind == "landscape":
        cw, ch, th, tf = geo["landscape"]
        list_h = ch + 8 + th
        inc = "VesperRowLandscape"
    elif kind == "provider":
        cw, ch, th, tf = geo["provider"]
        list_h = ch + 8 + th
        inc = "VesperRowProviders"
    else:
        cw, ch, th, tf = geo["poster"]
        list_h = ch + 8 + th
        inc = "VesperRowPoster"
    rid = 51 + slot
    list_top = top + HEADER_OFFSET[density]
    cond = " + ".join(cond_parts)
    onup = "noop" if slot == 0 else str(rid - 1)
    # next row id in same deck is handled by the caller through slot order; ondown filled later
    return dict(inc=inc, rid=rid, top=top, list_top=list_top, list_h=list_h, card_w=cw, card_h=ch,
                title_h=th, title_font=tf, key=key, label=row["label"], content=row["content"],
                cond=cond, onup=onup)


def render_row(r, density, next_id):
    ondown = str(next_id) if next_id else "noop"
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
\t\t\t\t<param name="ondown" value="{ondown}"/>
\t\t\t</include>
'''


def row_conditions(key, extra=()):
    row = ROWS[key]
    parts = [f"!Skin.HasSetting(vesper_hide_{key})"]
    if not row.get("nohelper"):
        parts.append(HELPER)
    if row.get("trakt"):
        parts.append(TRAKT)
    parts.extend(extra)
    return parts


def deck(slots, density, cardformat=None):
    """slots: list of keys (may contain None to skip slot)."""
    out = []
    for i, key in enumerate(slots):
        if key is None:
            continue
        extra = []
        if cardformat == "landscape":
            extra.append("String.IsEqual(Skin.String(vesper_cardformat),landscape)")
        elif cardformat == "poster":
            extra.append("!String.IsEqual(Skin.String(vesper_cardformat),landscape)")
        conds = row_conditions(key, extra)
        force = "landscape" if cardformat == "landscape" and ROWS[key].get("kind") not in ("landscape", "provider") else None
        r = row_xml(i, density, key, conds, force_kind=force)
        nxt = 51 + i + 1 if i + 1 < len(slots) and slots[i + 1] is not None else None
        out.append(render_row(r, density, nxt))
    return "".join(out)


def page_window(wid, title_include=True, body="", onload=""):
    wtype = f' type="home"' if wid == "home" else ""
    idattr = "" if wid == "home" else ' id="%s"' % wid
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
{body}\t</controls>
</window>
'''


def decks_for(page):
    out = []
    out.append(f'\t\t<!-- Graphics profile: Leicht (static, max 2 active remote rows per view) -->\n\t\t<include condition="{LEICHT}">\n\t\t\t<definition>\n')
    out.append(define_wrap(page, "leicht"))
    out.append('\t\t\t</definition>\n\t\t</include>\n')
    for density, cond in (("compact", COMPACT), ("normal", NORMAL), ("wide", WIDE)):
        # poster variant (default)
        out.append(f'\t\t<include condition="{cond} + !String.IsEqual(Skin.String(vesper_cardformat),landscape)">\n\t\t\t<definition>\n')
        out.append(define_wrap(page, density, "poster"))
        out.append('\t\t\t</definition>\n\t\t</include>\n')
        if page in ("home", "movies", "shows"):
            out.append(f'\t\t<include condition="{cond} + String.IsEqual(Skin.String(vesper_cardformat),landscape)">\n\t\t\t<definition>\n')
            out.append(define_wrap(page, density, "landscape"))
            out.append('\t\t\t</definition>\n\t\t</include>\n')
    return "".join(out)


def define_wrap(page, density, cardformat=None):
    """Wrap rows in a <definition> block for conditional include."""
    slots = PAGE_DECKS[page](density)
    lines = []
    for i, key in enumerate(slots):
        if key is None:
            continue
        conds = []
        row = ROWS[key]
        # conditional variants chosen on Home
        if page == "home":
            pass
        if isinstance(key, tuple):
            continue
        # Home uses placeholder variants handled via key expansion below
        extra = []
        cf = cardformat
        if cf == "landscape":
            extra.append("String.IsEqual(Skin.String(vesper_cardformat),landscape)")
        elif cf == "poster":
            extra.append("!String.IsEqual(Skin.String(vesper_cardformat),landscape)")
        # conditions with trakt / notrakt variants
        if key.endswith(":trakt"):
            key = key[:-6]
            base = [f"!Skin.HasSetting(vesper_hide_{key})", HELPER, TRAKT]
        elif key.endswith(":nottrakt"):
            key = key[:-9]
            base = [f"!Skin.HasSetting(vesper_hide_{key})", HELPER, NOTRAKT]
        else:
            base = [f"!Skin.HasSetting(vesper_hide_{key})"]
            if not ROWS[key].get("nohelper"):
                base.append(HELPER)
            if ROWS[key].get("trakt"):
                base.append(TRAKT)
            if ROWS[key].get("cond"):
                base.append(ROWS[key]["cond"])
        base.extend(extra)
        force = None
        if cf == "landscape" and ROWS[key].get("kind") == "poster":
            force = "landscape"
        r = row_xml(i, density, key, base, force_kind=force)
        nxt = 51 + i + 1 if i + 1 < len(slots) and slots[i + 1] is not None else None
        lines.append(render_row(r, density, nxt))
    return "".join(lines)


def home_slots(density):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    t = ["continue_tv:trakt", "trend_movies:nottrakt", "trend_movies:trakt", "cinema:nottrakt", "cinema:trakt",
         "highlights_movies:nottrakt", "highlights_movies:trakt", "popular_movies:nottrakt", "popular_movies:trakt"]
    # build pair list: when trakt: continue_tv, trend, cinema, highlights; else trend, cinema, highlights, popular
    trakt_seq = ["continue_tv", "trend_movies", "cinema", "highlights_movies"]
    no_seq = ["trend_movies", "cinema", "highlights_movies", "popular_movies"]
    return [None] * n  # handled via specialised function


def home_define(density, cardformat=None):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    trakt_seq = ["continue_tv", "trend_movies", "cinema", "highlights_movies"]
    no_seq = ["trend_movies", "cinema", "highlights_movies", "popular_movies"]
    lines = []
    for i in range(n):
        for seq, tcond in ((trakt_seq, TRAKT), (no_seq, NOTRAKT)):
            key = seq[i]
            base = [f"!Skin.HasSetting(vesper_hide_{key})", HELPER, tcond]
            cf = cardformat
            if cf == "landscape":
                base.append("String.IsEqual(Skin.String(vesper_cardformat),landscape)")
            elif cf == "poster":
                base.append("!String.IsEqual(Skin.String(vesper_cardformat),landscape)")
            force = None
            if cf == "landscape" and ROWS[key].get("kind") not in ("landscape", "provider"):
                force = "landscape"
            r = row_xml(i, density, key, base, force_kind=force)
            nxt = 51 + i + 1 if i + 1 < n else None
            lines.append(render_row(r, density, nxt))
    return "".join(lines)


def movies_slots(density):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    seq = ["cinema", "trend_movies", "highlights_movies", "popular_movies"]
    return seq[:n]


def shows_slots(density):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    seq = ["trend_shows", "airing_shows", "highlights_shows", "new_shows"]
    return seq[:n]


def providers_slots(density):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    seq = ["provider_dir", "provider1", "provider2", "provider1_buy"]
    return seq[:n]


PAGE_DECKS = {
    "movies": movies_slots,
    "shows": shows_slots,
    "providers": providers_slots,
}


DECKS = {}


def _register(name, body):
    DECKS[name] = body
    return name


def build_decks(page):
    """Register row decks as named includes; return the reference block for the page."""
    refs = []
    name = _register(f"VesperDeck_{page}_leicht", home_define("leicht") if page == "home" else define_wrap(page, "leicht"))
    refs.append(f'\t\t<include condition="{esc(LEICHT)}">{name}</include>\n')
    for density, cond in (("compact", COMPACT), ("normal", NORMAL), ("wide", WIDE)):
        n1 = _register(f"VesperDeck_{page}_{density}_poster", home_define(density, "poster") if page == "home" else define_wrap(page, density, "poster"))
        refs.append(f'\t\t<include condition="{esc(cond + " + !String.IsEqual(Skin.String(vesper_cardformat),landscape)")}">{n1}</include>\n')
        if page in ("home", "movies", "shows"):
            n2 = _register(f"VesperDeck_{page}_{density}_landscape", home_define(density, "landscape") if page == "home" else define_wrap(page, density, "landscape"))
            refs.append(f'\t\t<include condition="{esc(cond + " + String.IsEqual(Skin.String(vesper_cardformat),landscape)")}">{n2}</include>\n')
    return "".join(refs)


HOME_ONLOAD = (
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_profile))">Skin.SetString(vesper_profile,leicht)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_accent))">Skin.SetString(vesper_accent,amber)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_density))">Skin.SetString(vesper_density,normal)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_region))">Skin.SetString(vesper_region,DE)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_bgintensity))">Skin.SetString(vesper_bgintensity,medium)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_cardformat))">Skin.SetString(vesper_cardformat,poster)</onload>\n'
    '\t<onload condition="String.IsEmpty(Skin.String(vesper_mylist_page))">Skin.SetString(vesper_mylist_page,1)</onload>\n'
    '\t<onload condition="!Skin.HasSetting(vesper_trakt_dismissed)">ActivateWindow(1106)</onload>\n'
)


def write_home():
    body = build_decks("home") + "\t\t<include>HelperMissingCard</include>\n"
    XML.joinpath("Home.xml").write_text(page_window("home", body=body, onload=HOME_ONLOAD), encoding="utf-8")


def write_simple_page(wid, page):
    body = build_decks(page) + "\t\t<include>HelperMissingCard</include>\n"
    XML.joinpath(f"Custom_{wid}_Vesper{page.capitalize()}.xml").write_text(page_window(wid, body=body), encoding="utf-8")


def write_providers():
    wid = 1102
    body = build_decks("providers") + "\t\t<include>HelperMissingCard</include>\n"
    # hint line when no preferred provider is configured
    body += '''\t\t<control type="label">
\t\t\t<left>396</left>
\t\t\t<top>174</top>
\t\t\t<width>1100</width>
\t\t\t<height>34</height>
\t\t\t<font>vesper_small</font>
\t\t\t<textcolor>FF6F6A61</textcolor>
\t\t\t<label>$LOCALIZE[31165]</label>
\t\t\t<visible>String.IsEmpty(Skin.String(vesper_provider1_id)) + System.AddonIsEnabled(plugin.video.themoviedb.helper)</visible>
\t\t</control>
'''
    XML.joinpath(f"Custom_{wid}_VesperProviders.xml").write_text(page_window(wid, body=body), encoding="utf-8")


MYLIST_TABS = '''\t\t<control type="grouplist" id="7800">
\t\t\t<left>360</left>
\t\t\t<top>126</top>
\t\t\t<width>1484</width>
\t\t\t<height>52</height>
\t\t\t<orientation>horizontal</orientation>
\t\t\t<itemgap>12</itemgap>
\t\t\t<control type="button" id="7801">
\t\t\t\t<width>220</width>
\t\t\t\t<height>46</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>FFF2ECE2</textcolor>
\t\t\t\t<focusedcolor>FFF2ECE2</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31111]</label>
\t\t\t\t<onclick>Skin.SetString(vesper_mylist_page,1)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="7802">
\t\t\t\t<width>220</width>
\t\t\t\t<height>46</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>FFF2ECE2</textcolor>
\t\t\t\t<focusedcolor>FFF2ECE2</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="24" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31112]</label>
\t\t\t\t<onclick>Skin.SetString(vesper_mylist_page,2)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="7803">
\t\t\t\t<width>220</width>
\t\t\t\t<height>46</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>FFF2ECE2</textcolor>
\t\t\t\t<focusedcolor>FFF2ECE2</focusedcolor>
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
\t\t\t<top>196</top>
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
\t\t\t\t<height>46</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>FFF2ECE2</textcolor>
\t\t\t\t<label>$LOCALIZE[31170]</label>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>30</left>
\t\t\t\t<top>76</top>
\t\t\t\t<width>780</width>
\t\t\t\t<height>60</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>FFA29C92</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31172]</label>
\t\t\t</control>
\t\t\t<control type="button" id="7811">
\t\t\t\t<left>860</left>
\t\t\t\t<top>44</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>62</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>FFF2ECE2</textcolor>
\t\t\t\t<focusedcolor>FFF2ECE2</focusedcolor>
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


def mylist_decks(density):
    """Return XML for the three My-Lists pages of one density."""
    out = []
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    pages = {
        1: [["continue_tv", "continue_movie", "watchlist_movie", "watchlist_tv"],
            ["local_inprogress", "local_recent", "local_episodes", None]],
        2: [["history_movie", "history_tv", "favorites_movie", "favorites_tv"],
            ["local_recent", "local_episodes", None, None]],
        3: [["nextepisodes", "recommendations_movie", "recommendations_tv", None],
            ["local_inprogress", "local_recent", None, None]],
    }
    for pg in (1, 2, 3):
        if pg == 1:
            pcond = '!String.IsEqual(Skin.String(vesper_mylist_page),2) + !String.IsEqual(Skin.String(vesper_mylist_page),3)'
        else:
            pcond = f'String.IsEqual(Skin.String(vesper_mylist_page),{pg})'
        # top offset below tabs
        for variant, seq, tcond in (("trakt", pages[pg][0], TRAKT), ("local", pages[pg][1], NOTRAKT)):
            lines = []
            for i in range(min(n, len(seq))):
                key = seq[i]
                if key is None:
                    continue
                row = ROWS[key]
                conds = [pcond, f"!Skin.HasSetting(vesper_hide_{key})", HELPER if not row.get("nohelper") else "true"]
                if variant == "trakt":
                    conds.append(TRAKT)
                else:
                    conds.append(NOTRAKT)
                force = None
                if density != "leicht" and row.get("kind") not in ("landscape", "provider") and variant == "trakt":
                    # personal poster rows follow the card format on My List page? keep poster for clarity
                    pass
                r = row_xml(i, density, key, conds, force_kind=force)
                # shift everything down below tabs
                r["top"] += 60
                r["list_top"] += 60
                nxt = 51 + i + 1 if i + 1 < min(n, len(seq)) and seq[i + 1] is not None else None
                lines.append(render_row(r, density, nxt))
            if lines:
                out.append("".join(lines))
    return "".join(out)


def write_mylist():
    body = []
    body.append('\t\t<!-- tabs: Fortsetzen / Verlauf / Entdecken -->\n')
    body.append(MYLIST_TABS)
    refs = []
    n1 = _register("VesperDeck_mylist_leicht", mylist_define("leicht"))
    refs.append(f'\t\t<include condition="{esc(LEICHT)}">{n1}</include>\n')
    for density, cond in (("compact", COMPACT), ("normal", NORMAL), ("wide", WIDE)):
        nm = _register(f"VesperDeck_mylist_{density}", mylist_define(density))
        refs.append(f'\t\t<include condition="{esc(cond)}">{nm}</include>\n')
    body.append("".join(refs))
    body.append('\t\t<include>HelperMissingCard</include>\n')
    body.append(TRAKT_HINT)
    win = page_window("1103", body="", onload=MYLIST_ONLOAD)
    win = win.replace("\t</controls>", "".join(body) + "\t</controls>")
    XML.joinpath("Custom_1103_VesperMylist.xml").write_text(win, encoding="utf-8")


def mylist_define(density):
    n = {"leicht": 2, "normal": 3, "compact": 4, "wide": 2}[density]
    pages = {
        1: [["continue_tv", "continue_movie", "watchlist_movie", "watchlist_tv"],
            ["local_inprogress", "local_recent", "local_episodes", None]],
        2: [["history_movie", "history_tv", "favorites_movie", "favorites_tv"],
            ["local_recent", "local_episodes", None, None]],
        3: [["nextepisodes", "recommendations_movie", "recommendations_tv", None],
            ["local_inprogress", "local_recent", None, None]],
    }
    lines = []
    for pg in (1, 2, 3):
        if pg == 1:
            pcond = '!String.IsEqual(Skin.String(vesper_mylist_page),2) + !String.IsEqual(Skin.String(vesper_mylist_page),3)'
        else:
            pcond = f'String.IsEqual(Skin.String(vesper_mylist_page),{pg})'
        for variant, seq, tcond in (("trakt", pages[pg][0], TRAKT), ("local", pages[pg][1], NOTRAKT)):
            for i in range(min(n, len(seq))):
                key = seq[i]
                if key is None:
                    continue
                row = ROWS[key]
                conds = [pcond, f"!Skin.HasSetting(vesper_hide_{key})", HELPER if not row.get("nohelper") else "true", tcond]
                for old in (' + true', 'true + '):
                    conds = [c for c in conds if c != 'true']
                r = row_xml(i, density, key, conds)
                r["top"] += 60
                r["list_top"] += 60
                nxt = 51 + i + 1 if i + 1 < min(n, len(seq)) and seq[i + 1] is not None else None
                lines.append(render_row(r, density, nxt))
    return "".join(lines)


def main():
    XML.mkdir(parents=True, exist_ok=True)
    write_home()
    write_simple_page(1100, "movies")
    write_simple_page(1101, "shows")
    write_providers()
    write_mylist()
    rows = ['<?xml version="1.0" encoding="UTF-8"?>\n<includes>\n']
    rows.append('\t<!-- Generated by build/gen_pages.py: one named include per page/density/card-format deck -->\n')
    for name, body in DECKS.items():
        rows.append(f'\t<include name="{name}">\n{body}\t</include>\n')
    rows.append('</includes>\n')
    XML.joinpath("Includes_Rows.xml").write_text("".join(rows), encoding="utf-8")
    print(f"pages written ({len(DECKS)} decks)")


if __name__ == "__main__":
    main()
