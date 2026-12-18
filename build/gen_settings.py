#!/usr/bin/env python3
"""Generates VESPER's settings UI: Custom_1105_VesperSettings.xml (page) and
SkinSettings.xml (Kodi skin settings window), sharing Includes_Settings.xml.

All keys are additive under vesper_*; existing 1.0 keys keep their meaning so
settings survive an update. New keys default through Home.xml onload and the
variable fallbacks in Variables.xml.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "skin.vesper" / "xml"

ACC = 'colordiffuse="$VAR[AccentColor]"'
W = "$VAR[ColorPrimary]"
DIM = "$VAR[ColorDim]"
MUTE = "$VAR[ColorMute]"


def radio(i, label, onclick, selected, vis="true"):
    click = "".join(f"\n\t\t\t\t<onclick>{c}</onclick>" for c in onclick)
    return f'''\t\t\t<control type="radiobutton" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<texturefocus border="24" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<radioposx>14</radioposx>
\t\t\t\t<radiowidth>30</radiowidth>
\t\t\t\t<radioheight>30</radioheight>
\t\t\t\t<textoffsetx>66</textoffsetx>
\t\t\t\t<textureradioonfocus {ACC}>icons/radio_on.png</textureradioonfocus>
\t\t\t\t<textureradioonnofocus {ACC}>icons/radio_on.png</textureradioonnofocus>
\t\t\t\t<textureradioofffocus colordiffuse="{MUTE}">icons/radio_off.png</textureradioofffocus>
\t\t\t\t<textureradiooffnofocus colordiffuse="{MUTE}">icons/radio_off.png</textureradiooffnofocus>
\t\t\t\t<label>{label}</label>
\t\t\t\t<selected>{selected}</selected>{click}
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def button(i, label, onclick, vis="true"):
    click = "".join(f"\n\t\t\t\t<onclick>{c}</onclick>" for c in onclick)
    return f'''\t\t\t<control type="button" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>FFFFFFFF</focusedcolor>
\t\t\t\t<texturefocus border="24" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>{label}</label>{click}
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def header(i, label, vis="true"):
    return f'''\t\t\t<control type="label" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<label>{label}</label>
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def note(i, label, vis="true"):
    return f'''\t\t\t<control type="label" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{MUTE}</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>{label}</label>
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def group(gid, cat, rows):
    cond = f"String.IsEqual(Skin.String(vesper_settings_cat),{cat})"
    if cat == "einfach":
        cond = cond + " | String.IsEmpty(Skin.String(vesper_settings_cat))"
    return f'''\t\t<control type="grouplist" id="{gid}">
\t\t\t<left>700</left>
\t\t\t<top>150</top>
\t\t\t<width>1188</width>
\t\t\t<height>840</height>
\t\t\t<orientation>vertical</orientation>
\t\t\t<itemgap>4</itemgap>
\t\t\t<onleft>8000</onleft>
\t\t\t<onright>noop</onright>
\t\t\t<onup>{gid}</onup>
\t\t\t<ondown>{gid}</ondown>
\t\t\t<onleft>8000</onleft>
\t\t\t<visible>{cond}</visible>
\t\t\t<pagecontrol>{gid}60</pagecontrol>
{''.join(rows)}\t\t</control>
\t\t<control type="scrollbar" id="{gid}60">
\t\t\t<left>1900</left>
\t\t\t<top>160</top>
\t\t\t<width>14</width>
\t\t\t<bottom>80</bottom>
\t\t\t<orientation>vertical</orientation>
\t\t\t<texturesliderbackground>progress/scroll_bg.png</texturesliderbackground>
\t\t\t<texturesliderbar {ACC}>progress/scroll_bar.png</texturesliderbar>
\t\t\t<textureslidernib />
\t\t\t<textureslidernibfocus />
\t\t\t<onleft>{gid}</onleft>
\t\t\t<onright>noop</onright>
\t\t\t<visible>{cond}</visible>
\t\t</control>
'''


CATS = [
    ("einfach", 8100, "31180"),
    ("menu", 8200, "31210"),
    ("rows", 8300, "31211"),
    ("sources", 8400, "31227"),
    ("layout", 8500, "31244"),
    ("accounts", 8600, "31226"),
    ("system", 8700, "31223"),
    ("about", 8800, "31221"),
]

MENU_ITEMS = [
    ("start", "31100"), ("filme", "31101"), ("serien", "31102"), ("anbieter", "31103"),
    ("suche", "31104"), ("mylist", "31105"), ("settings", "31106"),
]

ROW_ITEMS = [
    ("trend_movies", "31117"), ("cinema", "31118"), ("highlights_movies", "31120"), ("popular_movies", "31119"),
    ("trend_shows", "31117"), ("airing_shows", "31122"), ("highlights_shows", "31120"), ("new_shows", "31123"),
]

# Source cycling order and defaults per catalogue row: (row key, row label, options, default option)
ROW_SOURCES = [
    ("trend_movies", "31117", ["trend", "cinema", "popular", "highlights"], "trend"),
    ("cinema", "31118", ["cinema", "trend", "popular", "highlights"], "cinema"),
    ("popular_movies", "31119", ["popular", "trend", "cinema", "highlights"], "popular"),
    ("highlights_movies", "31120", ["highlights", "trend", "cinema", "popular"], "highlights"),
    ("trend_shows", "31117", ["trend", "airing", "highlights", "new"], "trend"),
    ("airing_shows", "31122", ["airing", "trend", "highlights", "new"], "airing"),
    ("highlights_shows", "31120", ["highlights", "trend", "airing", "new"], "highlights"),
    ("new_shows", "31123", ["new", "trend", "airing", "highlights"], "new"),
]

ACCENTS = [
    ("cyan", "31388"), ("violet", "31389"), ("magenta", "31390"), ("azure", "31391"),
    ("amber", "31187"), ("copper", "31188"), ("sage", "31189"), ("ice", "31190"), ("lavender", "31191"),
]

ORDER_PAGES = [
    ("home", "31399", [("standard", "31331"), ("cinema_first", "31403")]),
    ("movies", "31400", [("standard", "31331"), ("trend_first", "31404"), ("popular_first", "31405")]),
    ("shows", "31401", [("standard", "31331"), ("airing_first", "31406"), ("new_first", "31407")]),
    ("providers", "31402", [("standard", "31331"), ("mine_first", "31408")]),
]


def cat_list():
    items = []
    for key, gid, lid in CATS:
        items.append(f'''\t\t\t\t<item>
\t\t\t\t\t<label>$LOCALIZE[{lid}]</label>
\t\t\t\t\t<onclick>Skin.SetString(vesper_settings_cat,{key})</onclick>
\t\t\t\t</item>
''')
    nav = []
    for key, gid, _lid in CATS:
        if key == "einfach":
            cond = "String.IsEqual(Skin.String(vesper_settings_cat),einfach) | String.IsEmpty(Skin.String(vesper_settings_cat))"
        else:
            cond = f"String.IsEqual(Skin.String(vesper_settings_cat),{key})"
        nav.append(f'\t\t\t\t<onright condition="{cond}">{gid}</onright>\n')
    return f'''\t\t<control type="fixedlist" id="8000">
\t\t\t<left>360</left>
\t\t\t<top>150</top>
\t\t\t<width>300</width>
\t\t\t<height>840</height>
\t\t\t<orientation>vertical</orientation>
\t\t\t<onleft>9000</onleft>
\t\t\t<onright>8100</onright>
{''.join(nav)}\t\t\t<onup>8000</onup>
\t\t\t<ondown>8000</ondown>
\t\t\t<itemlayout width="300" height="76">
\t\t\t\t<control type="icon">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>12</top>
\t\t\t\t\t<width>8</width>
\t\t\t\t\t<height>42</height>
\t\t\t\t\t<texture {ACC}>focus/focus_line.png</texture>
\t\t\t\t\t<visible>String.IsEqual(ListItem.Label,$INFO[Control.GetLabel(8100)])</visible>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>24</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>276</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<font>vesper_body</font>
\t\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t</control>
\t\t\t</itemlayout>
\t\t\t<focusedlayout width="300" height="76">
\t\t\t\t<control type="image">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>4</top>
\t\t\t\t\t<width>300</width>
\t\t\t\t\t<height>58</height>
\t\t\t\t\t<texture border="24">focus/focus_frame.png</texture>
\t\t\t\t\t<visible>ControlGroup(8000).HasFocus</visible>
\t\t\t\t</control>
\t\t\t\t<control type="image">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>10</top>
\t\t\t\t\t<width>300</width>
\t\t\t\t\t<height>46</height>
\t\t\t\t\t<texture border="24" {ACC}>buttons/btn_focus.png</texture>
\t\t\t\t\t<visible>ControlGroup(8000).HasFocus</visible>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>24</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>276</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t<textcolor>FFFFFFFF</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t<visible>ControlGroup(8000).HasFocus</visible>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>24</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>276</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<font>vesper_body</font>
\t\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t<visible>!ControlGroup(8000).HasFocus</visible>
\t\t\t\t</control>
\t\t\t</focusedlayout>
\t\t\t<content>
{''.join(items)}\t\t\t</content>
\t\t</control>
'''


def source_cycle(row_key, options, default):
    clicks = []
    for idx, opt in enumerate(options):
        nxt = options[(idx + 1) % len(options)]
        if opt == default:
            cond = f"String.IsEmpty(Skin.String(vesper_src_{row_key})) | String.IsEqual(Skin.String(vesper_src_{row_key}),{opt})"
        else:
            cond = f"String.IsEqual(Skin.String(vesper_src_{row_key}),{opt})"
        clicks.append(f'<onclick condition="{cond}">Skin.SetString(vesper_src_{row_key},{nxt})</onclick>')
    return clicks


PRESET_NETFLIX = [
    "Skin.SetString(vesper_profile,leicht)",
    "Skin.SetString(vesper_layoutmode,hero)",
    "Skin.SetString(vesper_density,normal)",
    "Skin.SetString(vesper_cardformat,landscape)",
    "Skin.SetString(vesper_rowcount,2)",
    "Skin.SetString(vesper_bgintensity,medium)",
    "Skin.SetString(vesper_accent,cyan)",
    "Skin.SetString(vesper_colorstyle,neon)",
    "Skin.Reset(vesper_noanim)",
]
PRESET_KINO = [
    "Skin.SetString(vesper_profile,kino)",
    "Skin.SetString(vesper_layoutmode,rows)",
    "Skin.SetString(vesper_density,normal)",
    "Skin.SetString(vesper_cardformat,poster)",
    "Skin.SetString(vesper_rowcount,3)",
    "Skin.SetString(vesper_bgintensity,high)",
    "Skin.SetString(vesper_accent,amber)",
    "Skin.SetString(vesper_colorstyle,graphite)",
    "Skin.Reset(vesper_noanim)",
]
PRESET_KOMPAKT = [
    "Skin.SetString(vesper_profile,ausgewogen)",
    "Skin.SetString(vesper_layoutmode,rows)",
    "Skin.SetString(vesper_density,compact)",
    "Skin.SetString(vesper_cardformat,poster)",
    "Skin.Reset(vesper_rowcount)",
    "Skin.SetString(vesper_bgintensity,low)",
    "Skin.SetBool(vesper_noanim)",
]
PRESET_POSTER = [
    "Skin.SetString(vesper_profile,ausgewogen)",
    "Skin.SetString(vesper_layoutmode,rows)",
    "Skin.SetString(vesper_density,normal)",
    "Skin.SetString(vesper_cardformat,poster)",
    "Skin.SetString(vesper_rowcount,3)",
    "Skin.SetString(vesper_bgintensity,medium)",
    "Skin.Reset(vesper_noanim)",
]
PRESET_HERO_POSTER = [
    "Skin.SetString(vesper_profile,ausgewogen)",
    "Skin.SetString(vesper_layoutmode,hero)",
    "Skin.SetString(vesper_density,normal)",
    "Skin.SetString(vesper_cardformat,poster)",
    "Skin.SetString(vesper_rowcount,2)",
    "Skin.SetString(vesper_bgintensity,medium)",
    "Skin.SetString(vesper_accent,violet)",
    "Skin.SetString(vesper_colorstyle,neon)",
    "Skin.Reset(vesper_noanim)",
]

RESET_MENU = ["Skin.Reset(vesper_menu_hide_start)", "Skin.Reset(vesper_menu_hide_filme)",
              "Skin.Reset(vesper_menu_hide_serien)", "Skin.Reset(vesper_menu_hide_anbieter)",
              "Skin.Reset(vesper_menu_hide_suche)", "Skin.Reset(vesper_menu_hide_mylist)",
              "Skin.Reset(vesper_menu_hide_settings)", "Skin.Reset(vesper_menu_personal)"] + \
             [f"Skin.Reset(vesper_menu_name_{k})" for k, _ in MENU_ITEMS]
RESET_ROWS = [f"Skin.Reset(vesper_hide_{k})" for k, _ in ROW_ITEMS] + \
             [f"Skin.Reset(vesper_name_{k})" for k, _ in ROW_ITEMS] + \
             [f"Skin.Reset(vesper_order_{p})" for p, _, _ in ORDER_PAGES]
RESET_SOURCES = [f"Skin.Reset(vesper_src_{k})" for k, _, _, _ in ROW_SOURCES]
RESET_APPEARANCE = [
    "Skin.Reset(vesper_profile)", "Skin.Reset(vesper_accent)", "Skin.Reset(vesper_colorstyle)",
    "Skin.Reset(vesper_layoutmode)", "Skin.Reset(vesper_density)", "Skin.Reset(vesper_rowcount)",
    "Skin.Reset(vesper_bgintensity)", "Skin.Reset(vesper_cardformat)", "Skin.Reset(vesper_noanim)",
    "Skin.Reset(vesper_region)", "Skin.Reset(vesper_provider1_id)", "Skin.Reset(vesper_provider2_id)",
]


def settings_body():
    out = []
    out.append('\t\t<include>VesperBackdrop</include>\n')
    out.append('\t\t<include content="VesperRail">\n\t\t\t<param name="onright" value="8000"/>\n\t\t</include>\n')
    out.append('\t\t<include>VesperHeader</include>\n')
    out.append(cat_list())

    cats = {}

    # --- Einfach (8100) ------------------------------------------------------
    r = [header(8101, "$LOCALIZE[31182]")]
    r.append(radio(8102, "$LOCALIZE[31183]", ["Skin.SetString(vesper_profile,leicht)"], "String.IsEqual(Skin.String(vesper_profile),leicht) | String.IsEmpty(Skin.String(vesper_profile))"))
    r.append(radio(8103, "$LOCALIZE[31184]", ["Skin.SetString(vesper_profile,ausgewogen)"], "String.IsEqual(Skin.String(vesper_profile),ausgewogen)"))
    r.append(radio(8104, "$LOCALIZE[31185]", ["Skin.SetString(vesper_profile,kino)"], "String.IsEqual(Skin.String(vesper_profile),kino)"))
    r.append(header(8105, "$LOCALIZE[31392] / $LOCALIZE[31186]"))
    r.append(radio(8106, "$LOCALIZE[31386]", ["Skin.SetString(vesper_colorstyle,neon)"], "String.IsEqual(Skin.String(vesper_colorstyle),neon) | String.IsEmpty(Skin.String(vesper_colorstyle))"))
    r.append(radio(8107, "$LOCALIZE[31387]", ["Skin.SetString(vesper_colorstyle,graphite)"], "String.IsEqual(Skin.String(vesper_colorstyle),graphite)"))
    for idx, (val, lid) in enumerate(ACCENTS):
        sel = f"String.IsEqual(Skin.String(vesper_accent),{val})"
        if val == "cyan":
            sel = sel + " | String.IsEmpty(Skin.String(vesper_accent))"
        r.append(radio(8108 + idx, f"$LOCALIZE[{lid}]", [f"Skin.SetString(vesper_accent,{val})"], sel))
    r.append(header(8117, "$LOCALIZE[31192]"))
    r.append(radio(8118, "$LOCALIZE[31193]", ["Skin.SetString(vesper_density,compact)"], "String.IsEqual(Skin.String(vesper_density),compact)"))
    r.append(radio(8119, "$LOCALIZE[31194]", ["Skin.SetString(vesper_density,normal)"], "String.IsEqual(Skin.String(vesper_density),normal) | String.IsEmpty(Skin.String(vesper_density))"))
    r.append(radio(8120, "$LOCALIZE[31195]", ["Skin.SetString(vesper_density,wide)"], "String.IsEqual(Skin.String(vesper_density),wide)"))
    r.append(header(8121, "$LOCALIZE[31335]"))
    r.append(radio(8122, "$LOCALIZE[31395]", ["Skin.Reset(vesper_rowcount)"], "String.IsEmpty(Skin.String(vesper_rowcount))"))
    r.append(radio(8123, "$LOCALIZE[31412]", ["Skin.SetString(vesper_rowcount,2)"], "String.IsEqual(Skin.String(vesper_rowcount),2)"))
    r.append(radio(8124, "$LOCALIZE[31413]", ["Skin.SetString(vesper_rowcount,3)"], "String.IsEqual(Skin.String(vesper_rowcount),3)"))
    r.append(radio(8125, "$LOCALIZE[31414]", ["Skin.SetString(vesper_rowcount,4)"], "String.IsEqual(Skin.String(vesper_rowcount),4)"))
    r.append(header(8126, "$LOCALIZE[31198]"))
    r.append(radio(8127, "$LOCALIZE[31199]", ["Skin.SetString(vesper_region,DE)"], "String.IsEqual(Skin.String(vesper_region),DE) | String.IsEmpty(Skin.String(vesper_region))"))
    r.append(radio(8128, "$LOCALIZE[31200]", ["Skin.SetString(vesper_region,AT)"], "String.IsEqual(Skin.String(vesper_region),AT)"))
    r.append(radio(8129, "$LOCALIZE[31201]", ["Skin.SetString(vesper_region,CH)"], "String.IsEqual(Skin.String(vesper_region),CH)"))
    r.append(header(8130, "$LOCALIZE[31196] – 1"))
    r.append(radio(8131, "$LOCALIZE[31197]", ["Skin.Reset(vesper_provider1_id)"], "String.IsEmpty(Skin.String(vesper_provider1_id))"))
    for idx, (pid, name) in enumerate([(8, "Netflix"), (9, "Amazon Prime Video"), (337, "Disney Plus"), (350, "Apple TV+")]):
        r.append(radio(8132 + idx, name, [f"Skin.SetString(vesper_provider1_id,{pid})"], f"String.IsEqual(Skin.String(vesper_provider1_id),{pid})"))
    r.append(header(8136, "$LOCALIZE[31196] – 2"))
    r.append(radio(8137, "$LOCALIZE[31197]", ["Skin.Reset(vesper_provider2_id)"], "String.IsEmpty(Skin.String(vesper_provider2_id))"))
    for idx, (pid, name) in enumerate([(8, "Netflix"), (9, "Amazon Prime Video"), (337, "Disney Plus"), (350, "Apple TV+")]):
        r.append(radio(8138 + idx, name, [f"Skin.SetString(vesper_provider2_id,{pid})"], f"String.IsEqual(Skin.String(vesper_provider2_id),{pid})"))
    r.append(header(8142, "$LOCALIZE[31202]"))
    r.append(radio(8143, "$LOCALIZE[31350]", ["Skin.Reset(vesper_noanim)"], "!Skin.HasSetting(vesper_noanim)"))
    r.append(radio(8144, "$LOCALIZE[31349]", ["Skin.SetBool(vesper_noanim)"], "Skin.HasSetting(vesper_noanim)"))
    r.append(header(8145, "$LOCALIZE[31203]"))
    r.append(radio(8146, "$LOCALIZE[31204]", ["Skin.SetString(vesper_bgintensity,low)"], "String.IsEqual(Skin.String(vesper_bgintensity),low)"))
    r.append(radio(8147, "$LOCALIZE[31205]", ["Skin.SetString(vesper_bgintensity,medium)"], "String.IsEqual(Skin.String(vesper_bgintensity),medium) | String.IsEmpty(Skin.String(vesper_bgintensity))"))
    r.append(radio(8148, "$LOCALIZE[31206]", ["Skin.SetString(vesper_bgintensity,high)"], "String.IsEqual(Skin.String(vesper_bgintensity),high)"))
    cats[8100] = group(8100, "einfach", r)

    # --- Menü (8200) ---------------------------------------------------------
    r = [header(8201, "$LOCALIZE[31239]")]
    for idx, (key, lid) in enumerate(MENU_ITEMS):
        r.append(radio(8202 + idx, f"$LOCALIZE[{lid}]", [f"Skin.ToggleSetting(vesper_menu_hide_{key})"], f"!Skin.HasSetting(vesper_menu_hide_{key})"))
    r.append(header(8209, "$LOCALIZE[31409]"))
    for idx, (key, lid) in enumerate(MENU_ITEMS):
        r.append(button(8210 + idx, f"$LOCALIZE[31419]: $LOCALIZE[{lid}]", [f"Skin.SetString(vesper_menu_name_{key})"]))
    r.append(header(8217, "$LOCALIZE[31238]"))
    r.append(radio(8218, "$LOCALIZE[31331]", ["Skin.Reset(vesper_menu_personal)"], "!Skin.HasSetting(vesper_menu_personal)"))
    r.append(radio(8219, "$LOCALIZE[31105] / $LOCALIZE[31104] $LOCALIZE[31236]", ["Skin.SetBool(vesper_menu_personal)"], "Skin.HasSetting(vesper_menu_personal)"))
    r.append(button(8220, "$LOCALIZE[31218]", RESET_MENU))
    cats[8200] = group(8200, "menu", r)

    # --- Reihen (8300) -------------------------------------------------------
    r = [header(8301, "$LOCALIZE[31233]")]
    for idx, (key, lid) in enumerate(ROW_ITEMS):
        r.append(radio(8302 + idx, f"$LOCALIZE[{lid}]", [f"Skin.ToggleSetting(vesper_hide_{key})"], f"!Skin.HasSetting(vesper_hide_{key})"))
    r.append(header(8310, "$LOCALIZE[31232]"))
    for idx, (key, lid) in enumerate(ROW_ITEMS):
        r.append(button(8311 + idx, f"$LOCALIZE[31420]: $LOCALIZE[{lid}]", [f"Skin.SetString(vesper_name_{key})"]))
    next_id = 8320
    for page, head_lid, opts in ORDER_PAGES:
        r.append(header(next_id, f"$LOCALIZE[{head_lid}]"))
        next_id += 1
        for okey, olid in opts:
            if okey == "standard":
                sel = f"String.IsEmpty(Skin.String(vesper_order_{page})) | String.IsEqual(Skin.String(vesper_order_{page}),standard)"
                click = f"Skin.Reset(vesper_order_{page})"
            else:
                sel = f"String.IsEqual(Skin.String(vesper_order_{page}),{okey})"
                click = f"Skin.SetString(vesper_order_{page},{okey})"
            r.append(radio(next_id, f"$LOCALIZE[{olid}]", [click], sel))
            next_id += 1
    r.append(button(next_id, "$LOCALIZE[31219]", RESET_ROWS))
    cats[8300] = group(8300, "rows", r)

    # --- Quellen (8400) ------------------------------------------------------
    r = [header(8401, "$LOCALIZE[31227]")]
    r.append(note(8402, "$LOCALIZE[31422]"))
    for idx, (key, lid, options, default) in enumerate(ROW_SOURCES):
        r.append(button(8403 + idx, f"$LOCALIZE[{lid}]: $VAR[SourceLabel_{key}]", source_cycle(key, options, default)))
    r.append(button(8411, "$LOCALIZE[31411]", RESET_SOURCES))
    cats[8400] = group(8400, "sources", r)

    # --- Layout (8500) -------------------------------------------------------
    r = [header(8501, "$LOCALIZE[31229]")]
    r.append(radio(8502, "$LOCALIZE[31230]", ["Skin.SetString(vesper_cardformat,poster)"], "String.IsEqual(Skin.String(vesper_cardformat),poster)"))
    r.append(radio(8503, "$LOCALIZE[31231]", ["Skin.SetString(vesper_cardformat,landscape)"], "!String.IsEqual(Skin.String(vesper_cardformat),poster)"))
    r.append(header(8504, "$LOCALIZE[31415]"))
    r.append(radio(8505, "$LOCALIZE[31416]", ["Skin.SetString(vesper_layoutmode,hero)"], "!String.IsEqual(Skin.String(vesper_layoutmode),rows)"))
    r.append(radio(8506, "$LOCALIZE[31417]", ["Skin.SetString(vesper_layoutmode,rows)"], "String.IsEqual(Skin.String(vesper_layoutmode),rows)"))
    r.append(header(8507, "$LOCALIZE[31213]"))
    r.append(button(8508, "$LOCALIZE[31393]", PRESET_NETFLIX))
    r.append(button(8509, "$LOCALIZE[31214]", PRESET_KINO))
    r.append(button(8510, "$LOCALIZE[31215]", PRESET_KOMPAKT))
    r.append(button(8511, "$LOCALIZE[31216]", PRESET_POSTER))
    r.append(button(8512, "$LOCALIZE[31394]", PRESET_HERO_POSTER))
    r.append(header(8513, "$LOCALIZE[31217]"))
    r.append(button(8514, "$LOCALIZE[31220]", RESET_APPEARANCE))
    r.append(button(8515, "$LOCALIZE[31218]", RESET_MENU))
    r.append(button(8516, "$LOCALIZE[31219]", RESET_ROWS))
    r.append(button(8517, "$LOCALIZE[31411]", RESET_SOURCES))
    r.append(button(8518, "$LOCALIZE[31248]", ["Skin.ResetSettings"]))
    cats[8500] = group(8500, "layout", r)

    # --- Konten (8600) -------------------------------------------------------
    helper_on = "System.AddonIsEnabled(plugin.video.themoviedb.helper)"
    r = [header(8601, "$LOCALIZE[31173]")]
    r.append(f'''\t\t\t<control type="label" id="8602">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>58</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$VAR[TraktStatusLabel]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8603">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>76</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31172]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8604">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>56</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{MUTE}</textcolor>
\t\t\t\t<label>$LOCALIZE[31333]</label>
\t\t\t</control>
''')
    r.append(button(8605, "$LOCALIZE[31177]", ["Skin.SetBool(vesper_trakt_dismissed)", "RunScript(plugin.video.themoviedb.helper,open_sync_provider_settings,addon_id=script.module.tmdbhelper.sync.trakt)"], helper_on))
    r.append(button(8606, "$LOCALIZE[31335]", ["Skin.SetBool(vesper_trakt_dismissed)", "InstallAddon(plugin.video.themoviedb.helper)"], "!System.AddonIsEnabled(plugin.video.themoviedb.helper)"))
    r.append(button(8607, "$LOCALIZE[31336]", ["Skin.SetBool(vesper_trakt_dismissed)", "Addon.OpenSettings(plugin.video.themoviedb.helper)"], helper_on))
    r.append(button(8608, "$LOCALIZE[31332]", ["Skin.Reset(vesper_trakt_dismissed)", "ActivateWindow(1106)"]))
    cats[8600] = group(8600, "accounts", r)

    # --- System (8700) -------------------------------------------------------
    r = [header(8701, "$LOCALIZE[31223]")]
    r.append(button(8702, "$LOCALIZE[31224]", ["ActivateWindow(settings)"]))
    r.append(button(8703, "$LOCALIZE[31225]", ["ActivateWindow(addonbrowser)"]))
    r.append(button(8704, "$LOCALIZE[31289] TMDb Helper", ["Addon.OpenSettings(plugin.video.themoviedb.helper)"], helper_on))
    r.append(button(8705, "$LOCALIZE[31289] Kodi", ["ActivateWindow(filemanager)"]))
    r.append(button(8706, "$LOCALIZE[31305]", ["ActivateWindow(systeminfo)"]))
    cats[8700] = group(8700, "system", r)

    # --- Über (8800) ---------------------------------------------------------
    r = [f'''\t\t\t<control type="image" id="8801">
\t\t\t\t<width>420</width>
\t\t\t\t<height>90</height>
\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t<texture>branding/wordmark.png</texture>
\t\t\t</control>
''']
    r.append(f'''\t\t\t<control type="label" id="8802">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$LOCALIZE[31222] $INFO[System.AddonVersion(skin.vesper)]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8803">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>90</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31128]</label>
\t\t\t</control>
''')
    r.append(note(8804, "$LOCALIZE[31428]"))
    r.append(button(8805, "$LOCALIZE[31427]", [
        "UpdateAddonRepos",
        "UpdateLocalAddons",
        "ActivateWindow(AddonBrowser,addons://updates/)"
    ]))
    r.append(button(8806, "$LOCALIZE[31248]", ["Skin.ResetSettings"]))
    cats[8800] = group(8800, "about", r)

    out.append("".join(cats[g] for _, g, _l in CATS))
    return "".join(out)


def main():
    body = settings_body()
    inc = f'''<?xml version="1.0" encoding="UTF-8"?>
<includes>
\t<!-- Generated by build/gen_settings.py: VESPER settings page shared by
\t     Custom_1105_VesperSettings.xml and SkinSettings.xml -->
\t<include name="VesperSettingsContent">
\t\t<definition>
{body}\t\t</definition>
\t</include>
</includes>
'''
    XML.joinpath("Includes_Settings.xml").write_text(inc, encoding="utf-8")
    page = '''<?xml version="1.0" encoding="UTF-8"?>
<window id="1105">
\t<defaultcontrol>8000</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<include>VesperSettingsContent</include>
\t</controls>
</window>
'''
    XML.joinpath("Custom_1105_VesperSettings.xml").write_text(page, encoding="utf-8")
    skin = '''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>8000</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<include>VesperSettingsContent</include>
\t</controls>
</window>
'''
    XML.joinpath("SkinSettings.xml").write_text(skin, encoding="utf-8")
    print("settings written")


if __name__ == "__main__":
    main()
