#!/usr/bin/env python3
"""Generates VESPER's settings UI: Custom_1105_VesperSettings.xml (page) and
SkinSettings.xml (Kodi skin settings window), sharing Includes_Settings.xml."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "skin.vesper" / "xml"

ACC = 'colordiffuse="$VAR[AccentColor]"'
W = 'FFF2ECE2'


def radio(i, label, onclick, selected, vis="true"):
    click = "".join(f"\n\t\t\t\t<onclick>{c}</onclick>" for c in onclick)
    return f'''\t\t\t<control type="radiobutton" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>66</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<texturefocus border="24" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<radioposx>14</radioposx>
\t\t\t\t<radiowidth>30</radiowidth>
\t\t\t\t<radioheight>30</radioheight>
\t\t\t\t<textoffsetx>66</textoffsetx>
\t\t\t\t<textureradioonfocus {ACC}>icons/radio_on.png</textureradioonfocus>
\t\t\t\t<textureradioonnofocus {ACC}>icons/radio_on.png</textureradioonnofocus>
\t\t\t\t<textureradioofffocus colordiffuse="FF6F6A61">icons/radio_off.png</textureradioofffocus>
\t\t\t\t<textureradiooffnofocus colordiffuse="FF6F6A61">icons/radio_off.png</textureradiooffnofocus>
\t\t\t\t<label>{label}</label>
\t\t\t\t<selected>{selected}</selected>{click}
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def button(i, label, onclick, vis="true"):
    click = "".join(f"\n\t\t\t\t<onclick>{c}</onclick>" for c in onclick)
    return f'''\t\t\t<control type="button" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>68</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<texturefocus border="24" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="24">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>{label}</label>{click}
\t\t\t\t<visible>{vis}</visible>
\t\t\t</control>
'''


def header(i, label, vis="true"):
    return f'''\t\t\t<control type="label" id="{i}">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>50</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>FFA29C92</textcolor>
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
\t\t\t<itemgap>6</itemgap>
\t\t\t<onleft>8000</onleft>
\t\t\t<onright>noop</onright>
\t\t\t<onup>{gid}</onup>
\t\t\t<ondown>{gid}</ondown>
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


def build_categories():
    cats = [
        ("einfach", "31180"),
        ("menu", "31210"),
        ("rows", "31211"),
        ("layout", "31244"),
        ("accounts", "31226"),
        ("system", "31223"),
        ("about", "31221"),
    ]
    items = []
    for key, lid in cats:
        items.append(f'''\t\t\t\t<item>
\t\t\t\t\t<label>$LOCALIZE[{lid}]</label>
\t\t\t\t\t<onclick>Skin.SetString(vesper_settings_cat,{key})</onclick>
\t\t\t\t</item>
''')
    return "".join(items)


CATS = [("einfach", 8100), ("menu", 8200), ("rows", 8300), ("layout", 8400), ("accounts", 8500), ("system", 8600), ("about", 8700)]


def cat_list():
    items = []
    for i, (key, lid) in enumerate([("einfach", "31180"), ("menu", "31210"), ("rows", "31211"), ("layout", "31244"), ("accounts", "31226"), ("system", "31223"), ("about", "31221")]):
        items.append(f'''\t\t\t\t<item>
\t\t\t\t\t<label>$LOCALIZE[{lid}]</label>
\t\t\t\t\t<onclick>Skin.SetString(vesper_settings_cat,{key})</onclick>
\t\t\t\t</item>
''')
    nav = []
    for key, gid in CATS:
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
\t\t\t<focusposition>3</focusposition>
\t\t\t<onleft>9000</onleft>
\t\t\t<onright>8100</onright>
{''.join(nav)}\t\t\t<onup>8000</onup>
\t\t\t<ondown>8000</ondown>
\t\t\t<itemlayout width="300" height="72">
\t\t\t\t<control type="icon">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>14</top>
\t\t\t\t\t<width>8</width>
\t\t\t\t\t<height>44</height>
\t\t\t\t\t<texture {ACC}>focus/focus_line.png</texture>
\t\t\t\t\t<visible>String.IsEqual(ListItem.Label,$INFO[Control.GetLabel(8100)])</visible>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>24</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>276</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<font>vesper_body</font>
\t\t\t\t\t<textcolor>FFA29C92</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t</control>
\t\t\t</itemlayout>
\t\t\t<focusedlayout width="300" height="72">
\t\t\t\t<control type="image">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>6</top>
\t\t\t\t\t<width>300</width>
\t\t\t\t\t<height>60</height>
\t\t\t\t\t<texture border="24" {ACC}>buttons/btn_focus.png</texture>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>24</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>276</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t</control>
\t\t\t</focusedlayout>
\t\t\t<content>
{''.join(items)}\t\t\t</content>
\t\t</control>
'''


def settings_body():
    out = []
    out.append('\t\t<include>VesperBackdrop</include>\n')
    out.append('\t\t<include content="VesperRail">\n\t\t\t<param name="onright" value="8000"/>\n\t\t</include>\n')
    out.append('\t\t<include>VesperHeader</include>\n')
    out.append(cat_list())
    acc = [("amber", "31187"), ("copper", "31188"), ("sage", "31189"), ("ice", "31190"), ("lavender", "31191")]

    def accent_radios(base, key):
        rows = []
        for idx, (val, lid) in enumerate(acc):
            sel = f"String.IsEqual(Skin.String(vesper_accent),{val})"
            if val == "amber":
                sel = sel + " | String.IsEmpty(Skin.String(vesper_accent))"
            rows.append(radio(base + idx, f"$LOCALIZE[{lid}]", [f"Skin.SetString(vesper_accent,{val})"], sel))
        return rows

    cats = {}
    # --- Einfach ---
    r = [header(8150, "$LOCALIZE[31182]")]
    r.append(radio(8101, "$LOCALIZE[31183]", ["Skin.SetString(vesper_profile,leicht)"], "String.IsEqual(Skin.String(vesper_profile),leicht) | String.IsEmpty(Skin.String(vesper_profile))"))
    r.append(radio(8102, "$LOCALIZE[31184]", ["Skin.SetString(vesper_profile,ausgewogen)"], "String.IsEqual(Skin.String(vesper_profile),ausgewogen)"))
    r.append(radio(8103, "$LOCALIZE[31185]", ["Skin.SetString(vesper_profile,kino)"], "String.IsEqual(Skin.String(vesper_profile),kino)"))
    r.append(header(8104, "$LOCALIZE[31186]"))
    r += accent_radios(8105, "accent")
    r.append(header(8110, "$LOCALIZE[31192]"))
    r.append(radio(8111, "$LOCALIZE[31193]", ["Skin.SetString(vesper_density,compact)"], "String.IsEqual(Skin.String(vesper_density),compact)"))
    r.append(radio(8112, "$LOCALIZE[31194]", ["Skin.SetString(vesper_density,normal)"], "String.IsEqual(Skin.String(vesper_density),normal) | String.IsEmpty(Skin.String(vesper_density))"))
    r.append(radio(8113, "$LOCALIZE[31195]", ["Skin.SetString(vesper_density,wide)"], "String.IsEqual(Skin.String(vesper_density),wide)"))
    r.append(header(8114, "$LOCALIZE[31198]"))
    r.append(radio(8115, "$LOCALIZE[31199]", ["Skin.SetString(vesper_region,DE)"], "String.IsEqual(Skin.String(vesper_region),DE) | String.IsEmpty(Skin.String(vesper_region))"))
    r.append(radio(8116, "$LOCALIZE[31200]", ["Skin.SetString(vesper_region,AT)"], "String.IsEqual(Skin.String(vesper_region),AT)"))
    r.append(radio(8117, "$LOCALIZE[31201]", ["Skin.SetString(vesper_region,CH)"], "String.IsEqual(Skin.String(vesper_region),CH)"))
    r.append(header(8118, "$LOCALIZE[31196] – 1"))
    r.append(radio(8119, "$LOCALIZE[31197]", ["Skin.Reset(vesper_provider1_id)"], "String.IsEmpty(Skin.String(vesper_provider1_id))"))
    for idx, (pid, name) in enumerate([(8, "Netflix"), (9, "Amazon Prime Video"), (337, "Disney Plus"), (350, "Apple TV+")]):
        r.append(radio(8120 + idx, name, [f"Skin.SetString(vesper_provider1_id,{pid})"], f"String.IsEqual(Skin.String(vesper_provider1_id),{pid})"))
    r.append(header(8130, "$LOCALIZE[31196] – 2"))
    r.append(radio(8131, "$LOCALIZE[31197]", ["Skin.Reset(vesper_provider2_id)"], "String.IsEmpty(Skin.String(vesper_provider2_id))"))
    for idx, (pid, name) in enumerate([(8, "Netflix"), (9, "Amazon Prime Video"), (337, "Disney Plus"), (350, "Apple TV+")]):
        r.append(radio(8132 + idx, name, [f"Skin.SetString(vesper_provider2_id,{pid})"], f"String.IsEqual(Skin.String(vesper_provider2_id),{pid})"))
    r.append(header(8140, "$LOCALIZE[31202]"))
    r.append(radio(8141, "$LOCALIZE[31350]", ["Skin.Reset(vesper_noanim)"], "!Skin.HasSetting(vesper_noanim)"))
    r.append(radio(8142, "$LOCALIZE[31349]", ["Skin.SetBool(vesper_noanim)"], "Skin.HasSetting(vesper_noanim)"))
    r.append(header(8143, "$LOCALIZE[31203]"))
    r.append(radio(8144, "$LOCALIZE[31204]", ["Skin.SetString(vesper_bgintensity,low)"], "String.IsEqual(Skin.String(vesper_bgintensity),low)"))
    r.append(radio(8145, "$LOCALIZE[31205]", ["Skin.SetString(vesper_bgintensity,medium)"], "String.IsEqual(Skin.String(vesper_bgintensity),medium) | String.IsEmpty(Skin.String(vesper_bgintensity))"))
    r.append(radio(8146, "$LOCALIZE[31206]", ["Skin.SetString(vesper_bgintensity,high)"], "String.IsEqual(Skin.String(vesper_bgintensity),high)"))
    cats[8100] = group(8100, "einfach", r)

    # --- Menü ---
    menu_items = [
        ("start", "31100"), ("filme", "31101"), ("serien", "31102"), ("anbieter", "31103"),
        ("suche", "31104"), ("mylist", "31105"), ("settings", "31106"),
    ]
    r = [header(8250, "$LOCALIZE[31239]")]
    for idx, (key, lid) in enumerate(menu_items):
        r.append(radio(8201 + idx, f"$LOCALIZE[{lid}]", [f"Skin.ToggleSetting(vesper_menu_hide_{key})"], f"!Skin.HasSetting(vesper_menu_hide_{key})"))
    r.append(header(8210, "$LOCALIZE[31238]"))
    r.append(radio(8211, "$LOCALIZE[31331]", ["Skin.Reset(vesper_menu_personal)"], "!Skin.HasSetting(vesper_menu_personal)"))
    r.append(radio(8212, "$LOCALIZE[31105] / $LOCALIZE[31104] $LOCALIZE[31236]", ["Skin.SetBool(vesper_menu_personal)"], "Skin.HasSetting(vesper_menu_personal)"))
    r.append(button(8220, "$LOCALIZE[31218]", ["Skin.Reset(vesper_menu_hide_start)", "Skin.Reset(vesper_menu_hide_filme)", "Skin.Reset(vesper_menu_hide_serien)", "Skin.Reset(vesper_menu_hide_anbieter)", "Skin.Reset(vesper_menu_hide_suche)", "Skin.Reset(vesper_menu_hide_mylist)", "Skin.Reset(vesper_menu_hide_settings)", "Skin.Reset(vesper_menu_personal)"]))
    cats[8200] = group(8200, "menu", r)

    # --- Reihen ---
    row_items = [
        ("trend_movies", "31117"), ("cinema", "31118"), ("highlights_movies", "31120"), ("popular_movies", "31119"),
        ("trend_shows", "31117"), ("airing_shows", "31122"), ("highlights_shows", "31120"), ("new_shows", "31123"),
    ]
    r = [header(8350, "$LOCALIZE[31233]")]
    for idx, (key, lid) in enumerate(row_items):
        r.append(radio(8301 + idx, f"$LOCALIZE[{lid}]", [f"Skin.ToggleSetting(vesper_hide_{key})"], f"!Skin.HasSetting(vesper_hide_{key})"))
    r.append(header(8310, "$LOCALIZE[31232]"))
    for idx, (key, lid) in enumerate(row_items):
        r.append(button(8311 + idx, f"$LOCALIZE[31232]: $LOCALIZE[{lid}]", [f"Skin.SetString(vesper_name_{key})"]))
    r.append(button(8330, "$LOCALIZE[31219]", [f"Skin.Reset(vesper_hide_{k})" for k, _ in row_items] + [f"Skin.Reset(vesper_name_{k})" for k, _ in row_items]))
    cats[8300] = group(8300, "rows", r)

    # --- Layout ---
    r = [header(8450, "$LOCALIZE[31229]")]
    r.append(radio(8401, "$LOCALIZE[31230]", ["Skin.SetString(vesper_cardformat,poster)"], "!String.IsEqual(Skin.String(vesper_cardformat),landscape)"))
    r.append(radio(8402, "$LOCALIZE[31231]", ["Skin.SetString(vesper_cardformat,landscape)"], "String.IsEqual(Skin.String(vesper_cardformat),landscape)"))
    r.append(header(8403, "$LOCALIZE[31213]"))
    r.append(button(8404, "$LOCALIZE[31214]", ["Skin.SetString(vesper_profile,kino)", "Skin.SetString(vesper_density,normal)", "Skin.SetString(vesper_cardformat,poster)", "Skin.SetString(vesper_bgintensity,high)", "Skin.SetString(vesper_accent,amber)", "Skin.Reset(vesper_noanim)"], "true"))
    r.append(button(8405, "$LOCALIZE[31215]", ["Skin.SetString(vesper_profile,ausgewogen)", "Skin.SetString(vesper_density,compact)", "Skin.SetString(vesper_cardformat,poster)", "Skin.SetString(vesper_bgintensity,low)", "Skin.SetBool(vesper_noanim)"], "true"))
    r.append(button(8406, "$LOCALIZE[31216]", ["Skin.SetString(vesper_profile,ausgewogen)", "Skin.SetString(vesper_density,normal)", "Skin.SetString(vesper_cardformat,poster)", "Skin.SetString(vesper_bgintensity,medium)", "Skin.Reset(vesper_noanim)"], "true"))
    r.append(header(8407, "$LOCALIZE[31217]"))
    r.append(button(8408, "$LOCALIZE[31220]", ["Skin.Reset(vesper_profile)", "Skin.Reset(vesper_accent)", "Skin.Reset(vesper_density)", "Skin.Reset(vesper_bgintensity)", "Skin.Reset(vesper_cardformat)", "Skin.Reset(vesper_noanim)", "Skin.Reset(vesper_region)", "Skin.Reset(vesper_provider1_id)", "Skin.Reset(vesper_provider2_id)"]))
    r.append(button(8409, "$LOCALIZE[31218]", ["Skin.Reset(vesper_menu_hide_start)", "Skin.Reset(vesper_menu_hide_filme)", "Skin.Reset(vesper_menu_hide_serien)", "Skin.Reset(vesper_menu_hide_anbieter)", "Skin.Reset(vesper_menu_hide_suche)", "Skin.Reset(vesper_menu_hide_mylist)", "Skin.Reset(vesper_menu_hide_settings)", "Skin.Reset(vesper_menu_personal)"]))
    r.append(button(8410, "$LOCALIZE[31219]", [f"Skin.Reset(vesper_hide_{k})" for k, _ in row_items] + [f"Skin.Reset(vesper_name_{k})" for k, _ in row_items]))
    r.append(button(8411, "$LOCALIZE[31248]", ["Skin.ResetSettings"]))
    cats[8400] = group(8400, "layout", r)

    # --- Konten ---
    helper_on = "System.AddonIsEnabled(plugin.video.themoviedb.helper)"
    r = [header(8550, "$LOCALIZE[31173]")]
    r.append(f'''\t\t\t<control type="label" id="8501">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>60</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$VAR[TraktStatusLabel]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8502">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>80</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>FFA29C92</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31172]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8503">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>60</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>FF6F6A61</textcolor>
\t\t\t\t<label>$LOCALIZE[31333]</label>
\t\t\t</control>
''')
    r.append(button(8504, "$LOCALIZE[31177]", ["Skin.SetBool(vesper_trakt_dismissed)", "RunScript(plugin.video.themoviedb.helper,open_sync_provider_settings,addon_id=script.module.tmdbhelper.sync.trakt)"], helper_on))
    r.append(button(8505, "$LOCALIZE[31335]", ["Skin.SetBool(vesper_trakt_dismissed)", "InstallAddon(plugin.video.themoviedb.helper)"], "!System.AddonIsEnabled(plugin.video.themoviedb.helper)"))
    r.append(button(8506, "$LOCALIZE[31336]", ["Skin.SetBool(vesper_trakt_dismissed)", "Addon.OpenSettings(plugin.video.themoviedb.helper)"], helper_on))
    r.append(button(8507, "$LOCALIZE[31332]", ["Skin.Reset(vesper_trakt_dismissed)", "ActivateWindow(1106)"]))
    cats[8500] = group(8500, "accounts", r)

    # --- System ---
    r = [header(8650, "$LOCALIZE[31223]")]
    r.append(button(8601, "$LOCALIZE[31224]", ["ActivateWindow(settings)"]))
    r.append(button(8602, "$LOCALIZE[31225]", ["ActivateWindow(addonbrowser)"]))
    r.append(button(8603, "$LOCALIZE[31289] TMDb Helper", ["Addon.OpenSettings(plugin.video.themoviedb.helper)"], helper_on))
    r.append(button(8604, "$LOCALIZE[31289] Kodi", ["ActivateWindow(filemanager)"]))
    r.append(button(8605, "$LOCALIZE[31305]", ["ActivateWindow(systeminfo)"]))
    cats[8600] = group(8600, "system", r)

    # --- Über ---
    r = [f'''\t\t\t<control type="image" id="8701">
\t\t\t\t<width>420</width>
\t\t\t\t<height>90</height>
\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t<texture>branding/wordmark.png</texture>
\t\t\t</control>
''']
    r.append(f'''\t\t\t<control type="label" id="8702">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$LOCALIZE[31222] $INFO[System.AddonVersion(skin.vesper)]</label>
\t\t\t</control>
''')
    r.append(f'''\t\t\t<control type="label" id="8703">
\t\t\t\t<width>1180</width>
\t\t\t\t<height>90</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>FFA29C92</textcolor>
\t\t\t\t<wrapmultiline>true</wrapmultiline>
\t\t\t\t<label>$LOCALIZE[31128]</label>
\t\t\t</control>
''')
    r.append(button(8704, "$LOCALIZE[31248]", ["Skin.ResetSettings"]))
    cats[8700] = group(8700, "about", r)

    out.append("".join(cats[g] for _, g in CATS))
    return "".join(out)


def main():
    body = settings_body()
    inc = f'''<?xml version="1.0" encoding="UTF-8"?>
<includes>
	<!-- Generated by build/gen_settings.py: VESPER settings page shared by
	     Custom_1105_VesperSettings.xml and SkinSettings.xml -->
	<include name="VesperSettingsContent">
		<definition>
{body}		</definition>
	</include>
</includes>
'''
    XML.joinpath("Includes_Settings.xml").write_text(inc, encoding="utf-8")
    page = '''<?xml version="1.0" encoding="UTF-8"?>
<window id="1105">
	<defaultcontrol>8000</defaultcontrol>
	<backgroundcolor>background</backgroundcolor>
	<controls>
		<include>VesperSettingsContent</include>
	</controls>
</window>
'''
    XML.joinpath("Custom_1105_VesperSettings.xml").write_text(page, encoding="utf-8")
    skin = '''<?xml version="1.0" encoding="UTF-8"?>
<window>
	<defaultcontrol>8000</defaultcontrol>
	<backgroundcolor>background</backgroundcolor>
	<controls>
		<include>VesperSettingsContent</include>
	</controls>
</window>
'''
    XML.joinpath("SkinSettings.xml").write_text(skin, encoding="utf-8")
    print("settings written")


if __name__ == "__main__":
    main()
