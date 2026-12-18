#!/usr/bin/env python3
"""Generates VESPER's dialogs, playback OSD windows and generic system windows."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "skin.vesper" / "xml"

W = "$VAR[ColorPrimary]"
DIM = "$VAR[ColorDim]"
BODY = "$VAR[ColorBody]"
ACC = 'colordiffuse="$VAR[AccentColor]"'


def btn(i, label="", w=260, h=72, onclick="", cond_suffix="", extra=""):
    return f'''\t\t\t\t<control type="button" id="{i}">
\t\t\t\t\t<width>{w}</width>
\t\t\t\t\t<height>{h}</height>
\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t\t<align>center</align>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<label>{label}</label>
\t\t\t\t\t<onclick>{onclick}</onclick>{extra}
\t\t\t\t</control>
'''


def write(name, content):
    XML.joinpath(name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- DialogConfirm
write("DialogConfirm.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centertop>50%</centertop>
\t\t\t<centerleft>50%</centerleft>
\t\t\t<width>960</width>
\t\t\t<height>460</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>960</width>
\t\t\t\t<height>460</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="1">
\t\t\t\t<left>40</left>
\t\t\t\t<top>34</top>
\t\t\t\t<width>880</width>
\t\t\t\t<height>46</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label></label>
\t\t\t</control>
\t\t\t<control type="textbox" id="9">
\t\t\t\t<left>40</left>
\t\t\t\t<top>94</top>
\t\t\t\t<width>880</width>
\t\t\t\t<height>180</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>$VAR[ColorBody]</textcolor>
\t\t\t\t<autoscroll time="3000" delay="4000" repeat="5000">true</autoscroll>
\t\t\t</control>
\t\t\t<control type="progress" id="20">
\t\t\t\t<left>40</left>
\t\t\t\t<top>288</top>
\t\t\t\t<width>880</width>
\t\t\t\t<height>12</height>
\t\t\t\t<texturebg border="4">progress/bar_bg.png</texturebg>
\t\t\t\t<midtexture border="4" {ACC}>progress/bar_fill.png</midtexture>
\t\t\t\t<info>System.Progressbar</info>
\t\t\t</control>
\t\t\t<control type="grouplist" id="9000">
\t\t\t\t<left>0</left>
\t\t\t\t<top>340</top>
\t\t\t\t<width>960</width>
\t\t\t\t<height>90</height>
\t\t\t\t<orientation>horizontal</orientation>
\t\t\t\t<align>center</align>
\t\t\t\t<itemgap>16</itemgap>
{btn(11, "", 280, 68)}{btn(10, "", 280, 68)}{btn(12, "", 280, 68)}
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogNotification
write("DialogNotification.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<zorder>3</zorder>
\t<controls>
\t\t<control type="group">
\t\t\t<right>40</right>
\t\t\t<top>40</top>
\t\t\t<width>640</width>
\t\t\t<height>130</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>130</height>
\t\t\t\t<texture border="24">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="image" id="400">
\t\t\t\t<left>20</left>
\t\t\t\t<top>25</top>
\t\t\t\t<width>80</width>
\t\t\t\t<height>80</height>
\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t</control>
\t\t\t<control type="fadelabel" id="401">
\t\t\t\t<left>120</left>
\t\t\t\t<top>24</top>
\t\t\t\t<width>500</width>
\t\t\t\t<height>38</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<scroll>false</scroll>
\t\t\t</control>
\t\t\t<control type="fadelabel" id="402">
\t\t\t\t<left>120</left>
\t\t\t\t<top>66</top>
\t\t\t\t<width>500</width>
\t\t\t\t<height>50</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<scroll>false</scroll>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogBusy
write("DialogBusy.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="group">
\t\t\t<visible>!Window.IsActive(startup) + !Player.Caching</visible>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1920</width>
\t\t\t\t<height>1080</height>
\t\t\t\t<texture colordiffuse="88000000">colors/white.png</texture>
\t\t\t</control>
\t\t\t<control type="image">
\t\t\t\t<centerleft>50%</centerleft>
\t\t\t\t<centertop>50%</centertop>

\t\t\t\t<width>88</width>
\t\t\t\t<height>88</height>
\t\t\t\t<texture {ACC}>icons/spinner.png</texture>
\t\t\t\t<animation effect="rotate" center="auto" start="0" end="360" time="1200" loop="true" condition="!Skin.HasSetting(vesper_noanim)">Conditional</animation>
\t\t\t</control>
\t\t\t<control type="label" id="10">
\t\t\t\t<centerleft>50%</centerleft>
\t\t\t\t<centertop>50%</centertop>

\t\t\t\t<width>200</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<align>center</align>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogSelect
def select_list(lid, detailed):
    lbl2 = f'''
\t\t\t\t\t\t\t<control type="label">
\t\t\t\t\t\t\t\t<left>90</left>
\t\t\t\t\t\t\t\t<top>44</top>
\t\t\t\t\t\t\t\t<width>900</width>
\t\t\t\t\t\t\t\t<height>32</height>
\t\t\t\t\t\t\t\t<font>vesper_small</font>
\t\t\t\t\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t\t\t\t\t<label>$INFO[ListItem.Label2]</label>
\t\t\t\t\t\t\t</control>''' if detailed else ""
    iconblock = '''
\t\t\t\t\t\t\t<control type="image">
\t\t\t\t\t\t\t\t<left>20</left>
\t\t\t\t\t\t\t\t<top>8</top>
\t\t\t\t\t\t\t\t<width>56</width>
\t\t\t\t\t\t\t\t<height>56</height>
\t\t\t\t\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t\t\t\t\t<texture fallback="placeholder/poster_light.png">$INFO[ListItem.Art(poster)]</texture>
\t\t\t\t\t\t\t</control>''' if detailed else ""
    posterblock = "" if detailed else """
\t\t\t\t\t\t\t<control type="image">
\t\t\t\t\t\t\t\t<left>12</left>
\t\t\t\t\t\t\t\t<top>9</top>
\t\t\t\t\t\t\t\t<width>40</width>
\t\t\t\t\t\t\t\t<height>58</height>
\t\t\t\t\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t\t\t\t\t<texture fallback="placeholder/poster_light.png">$INFO[ListItem.Art(poster)]</texture>
\t\t\t\t\t\t\t</control>"""
    left = 90 if detailed else 68
    h = 76
    return f'''\t\t\t<control type="list" id="{lid}">
\t\t\t\t<left>40</left>
\t\t\t\t<top>110</top>
\t\t\t\t<width>1340</width>
\t\t\t\t<height>{520 if detailed else 560}</height>
\t\t\t\t<onleft>noop</onleft>
\t\t\t\t<onright>noop</onright>
\t\t\t\t<onup>{lid}</onup>
\t\t\t\t<ondown>{lid}</ondown>
\t\t\t\t<pagecontrol>50600</pagecontrol>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemlayout height="{h}">
\t\t\t\t\t<control type="group">{iconblock}{posterblock}
\t\t\t\t\t\t<control type="label">
\t\t\t\t\t\t\t<left>{left}</left>
\t\t\t\t\t\t\t<top>10</top>
\t\t\t\t\t\t\t<width>1180</width>
\t\t\t\t\t\t\t<height>38</height>
\t\t\t\t\t\t\t<font>vesper_body</font>
\t\t\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t\t</control>{lbl2}
\t\t\t\t\t</control>
\t\t\t\t</itemlayout>
\t\t\t\t<focusedlayout height="{h}">
\t\t\t\t\t<control type="group">
\t\t\t\t\t\t<control type="image">
\t\t\t\t\t\t\t<left>0</left>
\t\t\t\t\t\t\t<top>0</top>
\t\t\t\t\t\t\t<width>1340</width>
\t\t\t\t\t\t\t<height>{h}</height>
\t\t\t\t\t\t\t<aspectratio>scale</aspectratio>
\t\t\t\t\t\t\t<texture>$INFO[ListItem.Art(fanart)]</texture>
\t\t\t\t\t\t\t<colordiffuse>44FFFFFF</colordiffuse>
\t\t\t\t\t\t\t<visible>!String.IsEmpty(ListItem.Art(fanart))</visible>
\t\t\t\t\t\t</control>
\t\t\t\t\t\t<control type="image">
\t\t\t\t\t\t\t<left>0</left>
\t\t\t\t\t\t\t<top>2</top>
\t\t\t\t\t\t\t<right>0</right>
\t\t\t\t\t\t\t<bottom>2</bottom>
\t\t\t\t\t\t\t<texture border="20" {ACC}>buttons/btn_focus.png</texture>
\t\t\t\t\t\t</control>
\t\t\t\t\t\t<control type="image">
\t\t\t\t\t\t\t<left>0</left>
\t\t\t\t\t\t\t<top>12</top>
\t\t\t\t\t\t\t<width>8</width>
\t\t\t\t\t\t\t<height>40</height>
\t\t\t\t\t\t\t<texture {ACC}>focus/focus_line.png</texture>
\t\t\t\t\t\t</control>{iconblock}{posterblock}
\t\t\t\t\t\t<control type="label">
\t\t\t\t\t\t\t<left>{left}</left>
\t\t\t\t\t\t\t<top>10</top>
\t\t\t\t\t\t\t<width>1180</width>
\t\t\t\t\t\t\t<height>38</height>
\t\t\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t\t</control>{lbl2}
\t\t\t\t\t</control>
\t\t\t\t</focusedlayout>
\t\t\t</control>
'''
write("DialogSelect.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>3</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>90</top>
\t\t\t<width>1420</width>
\t\t\t<height>760</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1420</width>
\t\t\t\t<height>760</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="1">
\t\t\t\t<left>40</left>
\t\t\t\t<top>30</top>
\t\t\t\t<width>900</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t</control>
\t\t\t<control type="label" id="2">
\t\t\t\t<right>40</right>
\t\t\t\t<top>36</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>34</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t</control>
{select_list(3, False)}
{select_list(6, True)}
\t\t\t<control type="button" id="5">
\t\t\t\t<right>40</right>
\t\t\t\t<top>640</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>76</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="button" id="8">
\t\t\t\t<right>360</right>
\t\t\t\t<top>640</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>76</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="button" id="7">
\t\t\t\t<left>40</left>
\t\t\t\t<top>640</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>76</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31250]</label>
\t\t\t</control>
\t\t\t<control type="scrollbar" id="50600">
\t\t\t\t<right>20</right>
\t\t\t\t<top>120</top>
\t\t\t\t<width>14</width>
\t\t\t\t<bottom>110</bottom>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<texturesliderbackground>progress/scroll_bg.png</texturesliderbackground>
\t\t\t\t<texturesliderbar {ACC}>progress/scroll_bar.png</texturesliderbar>
\t\t\t\t<textureslidernib />
\t\t\t\t<textureslidernibfocus />
\t\t\t\t<onleft>3</onleft>
\t\t\t\t<onright>noop</onright>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogContextMenu
write("DialogContextMenu.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>996</defaultcontrol>
\t<coordinates>
\t\t<left>0</left>
\t\t<top>0</top>
\t</coordinates>
\t<controls>
\t\t<control type="group">
\t\t\t<control type="image" id="999">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>520</width>
\t\t\t\t<height>640</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="grouplist" id="996">
\t\t\t\t<left>20</left>
\t\t\t\t<top>20</top>
\t\t\t\t<width>480</width>
\t\t\t\t<height max="600">auto</height>
\t\t\t\t<usecontrolcoords>true</usecontrolcoords>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>6</itemgap>
\t\t\t</control>
\t\t\t<control type="button" id="1000">
\t\t\t\t<width>480</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogVolumeBar
write("DialogVolumeBar.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<zorder>4</zorder>
\t<controls>
\t\t<control type="group">
\t\t\t<visible>!Window.IsActive(startup)</visible>
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>56</top>

\t\t\t<width>640</width>
\t\t\t<height>84</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>84</height>
\t\t\t\t<texture border="24">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="image">
\t\t\t\t<left>24</left>
\t\t\t\t<top>22</top>
\t\t\t\t<width>40</width>
\t\t\t\t<height>40</height>
\t\t\t\t<texture colordiffuse="{W}">icons/audio.png</texture>
\t\t\t</control>
\t\t\t<control type="progress" id="29999">
\t\t\t\t<left>84</left>
\t\t\t\t<top>36</top>
\t\t\t\t<width>460</width>
\t\t\t\t<height>12</height>
\t\t\t\t<info>Player.Volume</info>
\t\t\t\t<texturebg border="4">progress/bar_bg.png</texturebg>
\t\t\t\t<midtexture border="4" {ACC}>progress/bar_fill.png</midtexture>
\t\t\t\t<visible>false</visible>
\t\t\t</control>
\t\t\t<control type="progress">
\t\t\t\t<left>84</left>
\t\t\t\t<top>36</top>
\t\t\t\t<width>460</width>
\t\t\t\t<height>12</height>
\t\t\t\t<info>Player.Volume</info>
\t\t\t\t<texturebg border="4">progress/bar_bg.png</texturebg>
\t\t\t\t<midtexture border="4" {ACC}>progress/bar_fill.png</midtexture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<right>24</right>
\t\t\t\t<top>20</top>
\t\t\t\t<width>70</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t\t<label>$INFO[Player.Volume]</label>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogSlider
write("DialogSlider.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>11</defaultcontrol>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>40</top>

\t\t\t<width>940</width>
\t\t\t<height>190</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>940</width>
\t\t\t\t<height>190</height>
\t\t\t\t<texture border="30">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="10">
\t\t\t\t<left>36</left>
\t\t\t\t<top>22</top>
\t\t\t\t<width>600</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t</control>
\t\t\t<control type="label" id="12">
\t\t\t\t<right>36</right>
\t\t\t\t<top>22</top>
\t\t\t\t<width>300</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t</control>
\t\t\t<control type="slider" id="11">
\t\t\t\t<left>36</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>868</width>
\t\t\t\t<height>30</height>
\t\t\t\t<texturesliderbar colordiffuse="00FFFFFF">progress/bar_fill.png</texturesliderbar>
\t\t\t\t<textureslidernib {ACC}>focus/focus_line.png</textureslidernib>
\t\t\t\t<textureslidernibfocus colordiffuse="{W}">focus/focus_line.png</textureslidernibfocus>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogNumeric
digits = []
for idx, lid in enumerate(range(12311, 12320)):
    digits.append((11 + idx, f"$LOCALIZE[{lid}]"))
num_btns = ""
# rows of 3: 11-13, 14-16, 17-19, then 20 (prev), 10 (0), 22 (next)
def numbtn(i, label, extra=""):
    return f'''\t\t\t\t\t<control type="button" id="{i}">
\t\t\t\t\t\t<width>140</width>
\t\t\t\t\t\t<height>110</height>
\t\t\t\t\t\t<font>vesper_h1</font>
\t\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t\t\t<align>center</align>
\t\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t\t<label>{label}</label>{extra}
\t\t\t\t\t</control>
'''
rows_xml = ""
for r in range(4):
    rows_xml += '\t\t\t\t<control type="grouplist">\n\t\t\t\t\t<height>112</height>\n\t\t\t\t\t<orientation>horizontal</orientation>\n\t\t\t\t\t<itemgap>4</itemgap>\n'
    for c in range(3):
        k = r * 3 + c
        if r < 3:
            i, lbl = digits[k]
            rows_xml += numbtn(i, lbl)
        else:
            if c == 0:
                rows_xml += f'''\t\t\t\t\t<control type="radiobutton" id="20">
\t\t\t\t\t\t<width>140</width>
\t\t\t\t\t\t<height>110</height>
\t\t\t\t\t\t<align>center</align>
\t\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t\t<textureradioonfocus {ACC}>icons/chevron-left.png</textureradioonfocus>
\t\t\t\t\t\t<textureradioonnofocus {ACC}>icons/chevron-left.png</textureradioonnofocus>
\t\t\t\t\t\t<textureradioofffocus colordiffuse="{DIM}">icons/chevron-left.png</textureradioofffocus>
\t\t\t\t\t\t<textureradiooffnofocus colordiffuse="{DIM}">icons/chevron-left.png</textureradiooffnofocus>
\t\t\t\t\t\t<radioposx>44</radioposx>
\t\t\t\t\t\t<radiowidth>52</radiowidth>
\t\t\t\t\t\t<radioheight>52</radioheight>
\t\t\t\t\t</control>
'''
            elif c == 1:
                rows_xml += numbtn(10, "$LOCALIZE[12310]")
            else:
                rows_xml += f'''\t\t\t\t\t<control type="radiobutton" id="22">
\t\t\t\t\t\t<width>140</width>
\t\t\t\t\t\t<height>110</height>
\t\t\t\t\t\t<align>center</align>
\t\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t\t<textureradioonfocus {ACC}>icons/chevron-right.png</textureradioonfocus>
\t\t\t\t\t\t<textureradioonnofocus {ACC}>icons/chevron-right.png</textureradioonnofocus>
\t\t\t\t\t\t<textureradioofffocus colordiffuse="{DIM}">icons/chevron-right.png</textureradioofffocus>
\t\t\t\t\t\t<textureradiooffnofocus colordiffuse="{DIM}">icons/chevron-right.png</textureradiooffnofocus>
\t\t\t\t\t\t<radioposx>44</radioposx>
\t\t\t\t\t\t<radiowidth>52</radiowidth>
\t\t\t\t\t\t<radioheight>52</radioheight>
\t\t\t\t\t</control>
'''
    rows_xml += '\t\t\t\t</control>\n'
write("DialogNumeric.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol always="true">21</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centertop>50%</centertop>
\t\t\t<centerleft>50%</centerleft>

\t\t\t<top>0</top>
\t\t\t<width>1360</width>
\t\t\t<height>840</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1360</width>
\t\t\t\t<height>840</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="textbox" id="1">
\t\t\t\t<left>40</left>
\t\t\t\t<top>30</top>
\t\t\t\t<width>960</width>
\t\t\t\t<height>80</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<aligny>center</aligny>
\t\t\t</control>
\t\t\t<control type="label" id="4">
\t\t\t\t<left>40</left>
\t\t\t\t<top>128</top>
\t\t\t\t<width>960</width>
\t\t\t\t<height>80</height>
\t\t\t\t<font>vesper_hero</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<aligny>center</aligny>
\t\t\t</control>
\t\t\t<control type="grouplist" id="4000">
\t\t\t\t<left>40</left>
\t\t\t\t<top>240</top>
\t\t\t\t<width>480</width>
\t\t\t\t<height>520</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>4</itemgap>
{rows_xml}\t\t\t</control>
\t\t\t<control type="grouplist" id="4010">
\t\t\t\t<left>560</left>
\t\t\t\t<top>240</top>
\t\t\t\t<width>400</width>
\t\t\t\t<height>300</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>12</itemgap>
{btn(21, "$LOCALIZE[31252]", 400, 88)}{btn(23, "$LOCALIZE[31312]", 400, 88)}
\t\t\t</control>
\t\t\t<control type="button" id="2">
\t\t\t\t<left>560</left>
\t\t\t\t<top>600</top>
\t\t\t\t<width>400</width>
\t\t\t\t<height>88</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31250]</label>
\t\t\t\t<onclick>Dialog.Close(10109)</onclick>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogExtendedProgressBar
write("DialogExtendedProgressBar.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<zorder>3</zorder>
\t<controls>
\t\t<control type="group">
\t\t\t<right>20</right>
\t\t\t<top>0</top>
\t\t\t<width>620</width>
\t\t\t<height>96</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>620</width>
\t\t\t\t<height>96</height>
\t\t\t\t<texture border="24">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="image">
\t\t\t\t<left>16</left>
\t\t\t\t<top>18</top>
\t\t\t\t<width>44</width>
\t\t\t\t<height>44</height>
\t\t\t\t<texture {ACC}>icons/spinner.png</texture>
\t\t\t\t<animation effect="rotate" center="auto" start="0" end="360" time="1200" loop="true" condition="!Skin.HasSetting(vesper_noanim)">Conditional</animation>
\t\t\t</control>
\t\t\t<control type="label" id="30">
\t\t\t\t<left>76</left>
\t\t\t\t<top>12</top>
\t\t\t\t<width>420</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t</control>
\t\t\t<control type="progress" id="32">
\t\t\t\t<left>76</left>
\t\t\t\t<top>58</top>
\t\t\t\t<width>400</width>
\t\t\t\t<height>10</height>
\t\t\t\t<texturebg border="3">progress/bar_bg.png</texturebg>
\t\t\t\t<midtexture border="3" {ACC}>progress/bar_fill.png</midtexture>
\t\t\t</control>
\t\t\t<control type="label" id="31">
\t\t\t\t<right>20</right>
\t\t\t\t<top>58</top>
\t\t\t\t<width>180</width>
\t\t\t\t<height>30</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogButtonMenu
items = [
    ("$LOCALIZE[13012]", "Quit()", "System.ShowExitButton"),
    ("$LOCALIZE[13016]", "Powerdown()", "System.CanPowerDown"),
    ("$LOCALIZE[13011]", "Suspend()", "System.CanSuspend"),
    ("$LOCALIZE[13010]", "Hibernate()", "System.CanHibernate"),
    ("$LOCALIZE[13013]", "Reset()", "System.CanReboot"),
    ("$LOCALIZE[13017]", "InhibitIdleShutdown(true)", "System.HasShutdown + !System.IdleShutdownInhibited"),
    ("$LOCALIZE[13018]", "InhibitIdleShutdown(false)", "System.HasShutdown + System.IdleShutdownInhibited"),
    ("$LOCALIZE[20126]", "System.LogOff", "System.HasLoginScreen | Integer.IsGreater(System.ProfileCount,1)"),
]
menu_xml = "".join(f'''\t\t\t\t<item>
\t\t\t\t\t<label>{l}</label>
\t\t\t\t\t<onclick>{c}</onclick>
\t\t\t\t\t<visible>{v}</visible>
\t\t\t\t</item>
''' for l, c, v in items)
write("DialogButtonMenu.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>9000</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<centertop>50%</centertop>

\t\t\t<top>0</top>
\t\t\t<width>640</width>
\t\t\t<height>680</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>680</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>36</left>
\t\t\t\t<top>30</top>
\t\t\t\t<width>560</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$LOCALIZE[13000]</label>
\t\t\t</control>
\t\t\t<control type="panel" id="9000">
\t\t\t\t<left>24</left>
\t\t\t\t<top>90</top>
\t\t\t\t<width>592</width>
\t\t\t\t<height>566</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<onup>9000</onup>
\t\t\t\t<ondown>9000</ondown>
\t\t\t\t<itemlayout width="592" height="72">
\t\t\t\t\t<control type="label">
\t\t\t\t\t\t<left>24</left>
\t\t\t\t\t\t<top>0</top>
\t\t\t\t\t\t<width>544</width>
\t\t\t\t\t\t<height>62</height>
\t\t\t\t\t\t<font>vesper_body</font>
\t\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t</control>
\t\t\t\t</itemlayout>
\t\t\t\t<focusedlayout width="592" height="72">
\t\t\t\t\t<control type="image">
\t\t\t\t\t\t<left>0</left>
\t\t\t\t\t\t<top>2</top>
\t\t\t\t\t\t<width>592</width>
\t\t\t\t\t\t<height>58</height>
\t\t\t\t\t\t<texture border="20" {ACC}>buttons/btn_focus.png</texture>
\t\t\t\t\t</control>
\t\t\t\t\t<control type="label">
\t\t\t\t\t\t<left>24</left>
\t\t\t\t\t\t<top>0</top>
\t\t\t\t\t\t<width>544</width>
\t\t\t\t\t\t<height>62</height>
\t\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t\t</control>
\t\t\t\t</focusedlayout>
\t\t\t\t<content>
{menu_xml}\t\t\t\t</content>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogKeyboard
kb_rows = [(100, "row1"), (120, "row2"), (140, "row3"), (160, "row4")]
kb = ""
for base, _ in kb_rows:
    kb += '\t\t\t<control type="grouplist">\n\t\t\t\t<left>320</left>\n\t\t\t\t<top>%d</top>\n\t\t\t\t<height>86</height>\n\t\t\t\t<orientation>horizontal</orientation>\n\t\t\t\t<itemgap>4</itemgap>\n' % (90 + (kb_rows.index((base, _))) * 92)
    for i in range(13):
        kb += f'''\t\t\t\t<control type="button" id="{base + i}">
\t\t\t\t\t<width>92</width>
\t\t\t\t\t<height>80</height>
\t\t\t\t\t<font>vesper_h2</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t\t<align>center</align>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t</control>
'''
    kb += '\t\t\t</control>\n'
kb_footer = '''\t\t\t<control type="grouplist">
\t\t\t\t<left>320</left>
\t\t\t\t<top>458</top>
\t\t\t\t<height>86</height>
\t\t\t\t<orientation>horizontal</orientation>
\t\t\t\t<itemgap>4</itemgap>
''' + "".join(f'''\t\t\t\t<control type="button" id="{i}">
\t\t\t\t\t<width>{w}</width>
\t\t\t\t\t<height>80</height>
\t\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t\t<align>center</align>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<label>{l}</label>
\t\t\t\t</control>
''' for i, w, l in [(304, 110, "$LOCALIZE[31332]"), (303, 110, "ABC"), (302, 110, "UMSCHALT"), (32, 380, "Leerzeichen"), (305, 92, "&#9664;"), (306, 92, "&#9654;"), (8, 110, "$LOCALIZE[31312]")]) + '\t\t\t</control>\n'
write("DialogKeyboard.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>312</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>120</top>
\t\t\t<width>1440</width>
\t\t\t<height>740</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1440</width>
\t\t\t\t<height>740</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="311">
\t\t\t\t<left>40</left>
\t\t\t\t<top>24</top>
\t\t\t\t<width>1360</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t</control>
\t\t\t<control type="edit" id="312">
\t\t\t\t<left>40</left>
\t\t\t\t<top>66</top>
\t\t\t\t<width>900</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<align>left</align>
\t\t\t</control>
\t\t\t<control type="button" id="300">
\t\t\t\t<right>40</right>
\t\t\t\t<top>66</top>
\t\t\t\t<width>200</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31252]</label>
\t\t\t</control>
\t\t\t<control type="button" id="301">
\t\t\t\t<right>260</right>
\t\t\t\t<top>66</top>
\t\t\t\t<width>200</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31250]</label>
\t\t\t</control>
{kb}{kb_footer}\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogAddonSettings
def setting_templates():
    base = f'''\t\t\t<control type="button" id="7">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="radiobutton" id="8">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>56</textoffsetx>
\t\t\t\t<radioposx>14</radioposx>
\t\t\t\t<radiowidth>30</radiowidth>
\t\t\t\t<radioheight>30</radioheight>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<textureradioonfocus {ACC}>icons/radio_on.png</textureradioonfocus>
\t\t\t\t<textureradioonnofocus {ACC}>icons/radio_on.png</textureradioonnofocus>
\t\t\t\t<textureradioofffocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradioofffocus>
\t\t\t\t<textureradiooffnofocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradiooffnofocus>
\t\t\t</control>
\t\t\t<control type="edit" id="12">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="spincontrolex" id="9">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="sliderex" id="13">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="image" id="11">
\t\t\t\t<left>429</left>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>2</height>
\t\t\t\t<texture colordiffuse="$VAR[ColorLine]">colors/white.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="14">
\t\t\t\t<left>429</left>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>52</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<aligny>center</aligny>
\t\t\t</control>
\t\t\t<control type="colorbutton" id="15">
\t\t\t\t<left>429</left>
\t\t\t\t<top>100</top>
\t\t\t\t<width>1060</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
'''
    return base

addon_settings = f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>5</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>80</top>
\t\t\t<width>1820</width>
\t\t\t<height>900</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1820</width>
\t\t\t\t<height>900</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="2">
\t\t\t\t<left>36</left>
\t\t\t\t<top>26</top>
\t\t\t\t<width>1500</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t</control>
\t\t\t<control type="grouplist" id="3">
\t\t\t\t<left>29</left>
\t\t\t\t<top>86</top>
\t\t\t\t<width>400</width>
\t\t\t\t<height>700</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<onleft>noop</onleft>
\t\t\t\t<onright>5</onright>
\t\t\t\t<onup>3</onup>
\t\t\t\t<ondown>3</ondown>
\t\t\t</control>
\t\t\t<control type="button" id="10">
\t\t\t\t<left>29</left>
\t\t\t\t<top>86</top>
\t\t\t\t<width>400</width>
\t\t\t\t<height>76</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>16</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="grouplist" id="5">
\t\t\t\t<left>449</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>1080</width>
\t\t\t\t<height>700</height>
\t\t\t\t<pagecontrol>60</pagecontrol>
\t\t\t\t<onleft>3</onleft>
\t\t\t\t<onright>60</onright>
\t\t\t\t<onup>5</onup>
\t\t\t\t<ondown>5</ondown>
\t\t\t</control>
\t\t\t<control type="textbox" id="6">
\t\t\t\t<left>449</left>
\t\t\t\t<top>804</top>
\t\t\t\t<width>1080</width>
\t\t\t\t<height>70</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<autoscroll time="3000" delay="5000" repeat="5000">true</autoscroll>
\t\t\t</control>
\t\t\t<control type="scrollbar" id="60">
\t\t\t\t<right>30</right>
\t\t\t\t<top>100</top>
\t\t\t\t<width>14</width>
\t\t\t\t<bottom>120</bottom>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<texturesliderbackground>progress/scroll_bg.png</texturesliderbackground>
\t\t\t\t<texturesliderbar {ACC}>progress/scroll_bar.png</texturesliderbar>
\t\t\t\t<textureslidernib />
\t\t\t\t<textureslidernibfocus />
\t\t\t</control>
{setting_templates()}\t\t</control>
\t</controls>
</window>
'''
write("DialogAddonSettings.xml", addon_settings)

# ---------------------------------------------------------------- DialogSettings (legacy settings dialog)
write("DialogSettings.xml", addon_settings.replace("<window>\n\t<defaultcontrol>5</defaultcontrol>", "<window>\n\t<defaultcontrol>5</defaultcontrol>"))

# ---------------------------------------------------------------- DialogVideoInfo
write("DialogVideoInfo.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
	<defaultcontrol always="true">8</defaultcontrol>
	<include>DialogScrim</include>
	<controls>
		<control type="group">
			<left>0</left>
			<top>0</top>
			<width>1920</width>
			<height>1080</height>
			<control type="image">
				<left>0</left>
				<top>0</top>
				<width>1920</width>
				<height>1080</height>
				<texture>backgrounds/hero_default.png</texture>
			</control>
			<control type="image">
				<left>0</left>
				<top>0</top>
				<width>1920</width>
				<height>1080</height>
				<texture background="true" fallback="backgrounds/fanart_default.png">$INFO[ListItem.Art(fanart)]</texture>
			</control>
			<control type="image">
				<left>0</left>
				<top>0</top>
				<width>1920</width>
				<height>1080</height>
				<texture>backgrounds/scrim_left.png</texture>
			</control>
			<control type="image">
				<left>0</left>
				<top>0</top>
				<width>1920</width>
				<height>1080</height>
				<texture>backgrounds/scrim_bottom.png</texture>
			</control>
			<control type="image" id="3">
				<left>110</left>
				<top>214</top>
				<width>300</width>
				<height>450</height>
				<aspectratio>keep</aspectratio>
				<texture background="true" fallback="placeholder/poster.png">$INFO[ListItem.Art(poster)]</texture>
			</control>
			<control type="image">
				<left>110</left>
				<top>690</top>
				<width>300</width>
				<height>450</height>
				<texture border="24">frames/poster_frame.png</texture>
			</control>
			<control type="image">
				<left>460</left>
				<top>150</top>
				<width>36</width>
				<height>6</height>
				<texture colordiffuse="$VAR[AccentColor]">focus/tick.png</texture>
			</control>
			<control type="label">
				<left>504</left>
				<top>134</top>
				<width>900</width>
				<height>34</height>
				<font>vesper_small_medium</font>
				<textcolor>{DIM}</textcolor>
				<label>$LOCALIZE[31426]</label>
			</control>
			<control type="label">
				<left>460</left>
				<top>176</top>
				<width>1300</width>
				<height>96</height>
				<font>vesper_title</font>
				<textcolor>{W}</textcolor>
				<wrapmultiline>true</wrapmultiline>
				<label>$INFO[ListItem.Title]</label>
			</control>
			<control type="label">
				<left>462</left>
				<top>280</top>
				<width>1300</width>
				<height>36</height>
				<font>vesper_small_medium</font>
				<textcolor>{DIM}</textcolor>
				<label>$INFO[ListItem.Year,,  ·  ]$INFO[ListItem.Genre,,  ·  ]$INFO[ListItem.Duration,,  ·  ]$INFO[ListItem.Rating]</label>
			</control>
			<control type="grouplist" id="5000">
				<left>460</left>
				<top>340</top>
				<width>1300</width>
				<height>160</height>
				<orientation>vertical</orientation>
				<itemgap>10</itemgap>
				<control type="grouplist">
					<orientation>horizontal</orientation>
					<itemgap>10</itemgap>
					<height>72</height>
{btn(8, "$LOCALIZE[31273]", 230, 58)}{btn(9, "$LOCALIZE[31274]", 230, 58)}{btn(11, "$LOCALIZE[31268]", 230, 58)}
				</control>
				<control type="grouplist">
					<orientation>horizontal</orientation>
					<itemgap>10</itemgap>
					<height>72</height>
{btn(5, "$LOCALIZE[31269]", 230, 58)}{btn(7, "$LOCALIZE[31423]", 230, 58)}{btn(6, "$LOCALIZE[31424]", 230, 58)}
				</control>
			</control>
			<control type="textbox" id="4">
				<left>460</left>
				<top>530</top>
				<width>1300</width>
				<height>300</height>
				<font>vesper_body</font>
				<textcolor>{BODY}</textcolor>
				<autoscroll time="3000" delay="5000" repeat="5000">true</autoscroll>
			</control>
			<control type="hidelist" id="50">
				<left>110</left>
				<top>700</top>
				<width>300</width>
				<height>240</height>
				<visible>false</visible>
			</control>
			<control type="button" id="10">
				<left>0</left>
				<top>0</top>
				<width>1</width>
				<height>1</height>
				<visible>false</visible>
			</control>
			<control type="button" id="12">
				<left>0</left>
				<top>0</top>
				<width>1</width>
				<height>1</height>
				<visible>false</visible>
			</control>
			<control type="button" id="13">
				<left>0</left>
				<top>0</top>
				<width>1</width>
				<height>1</height>
				<visible>false</visible>
			</control>
		</control>
	</controls>
</window>
''')

# ---------------------------------------------------------------- DialogSubtitles & simple dialogs
write("DialogSubtitles.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>100</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>80</top>
\t\t\t<width>1400</width>
\t\t\t<height>860</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1400</width>
\t\t\t\t<height>860</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="1">
\t\t\t\t<left>40</left>
\t\t\t\t<top>28</top>
\t\t\t\t<width>1300</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$LOCALIZE[31300]</label>
\t\t\t</control>
\t\t\t<control type="grouplist" id="100">
\t\t\t\t<left>40</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>720</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>6</itemgap>
\t\t\t</control>
\t\t\t<control type="button" id="110">
\t\t\t\t<left>40</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t\t<control type="grouplist" id="120">
\t\t\t\t<left>720</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>720</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>6</itemgap>
\t\t\t</control>
\t\t\t<control type="button" id="130">
\t\t\t\t<left>720</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>640</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogAddonInfo
write("DialogAddonInfo.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>100</defaultcontrol>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>90</top>
\t\t\t<width>1400</width>
\t\t\t<height>860</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1400</width>
\t\t\t\t<height>860</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="image" id="3">
\t\t\t\t<left>50</left>
\t\t\t\t<top>80</top>
\t\t\t\t<width>260</width>
\t\t\t\t<height>260</height>
\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t<texture fallback="icons/nav-settings.png">$INFO[ListItem.Icon]</texture>
\t\t\t</control>
\t\t\t<control type="label" id="2">
\t\t\t\t<left>350</left>
\t\t\t\t<top>50</top>
\t\t\t\t<width>1000</width>
\t\t\t\t<height>56</height>
\t\t\t\t<font>vesper_title</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t</control>
\t\t\t<control type="textbox" id="6">
\t\t\t\t<left>350</left>
\t\t\t\t<top>130</top>
\t\t\t\t<width>1000</width>
\t\t\t\t<height>360</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>$VAR[ColorBody]</textcolor>
\t\t\t\t<autoscroll time="3000" delay="5000" repeat="5000">true</autoscroll>
\t\t\t</control>
\t\t\t<control type="grouplist" id="100">
\t\t\t\t<left>350</left>
\t\t\t\t<top>520</top>
\t\t\t\t<width>1000</width>
\t\t\t\t<height>280</height>
\t\t\t\t<orientation>vertical</orientation>
\t\t\t\t<itemgap>10</itemgap>
\t\t\t\t<control type="button" id="101">
\t\t\t\t\t<width>420</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t</control>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- simple generic dialogs
def simple_dialog(name, title_label, list_id=50, extra=""):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<include>DialogScrim</include>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>110</top>
\t\t\t<width>1320</width>
\t\t\t<height>800</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1320</width>
\t\t\t\t<height>800</height>
\t\t\t\t<texture border="40">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label" id="1">
\t\t\t\t<left>40</left>
\t\t\t\t<top>28</top>
\t\t\t\t<width>900</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>{title_label}</label>
\t\t\t</control>
\t\t\t<control type="textbox" id="9">
\t\t\t\t<left>40</left>
\t\t\t\t<top>86</top>
\t\t\t\t<width>1240</width>
\t\t\t\t<height>240</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>$VAR[ColorBody]</textcolor>
\t\t\t</control>
{extra}\t\t</control>
\t</controls>
</window>
'''


for name, title in [
    ("DialogTextViewer.xml", ""),
    ("DialogMediaSource.xml", "$LOCALIZE[31289]"),
    ("DialogColorPicker.xml", ""),
    ("DialogPlayerProcessInfo.xml", "$LOCALIZE[31305]"),
    ("DialogVideoManager.xml", ""),
    ("DialogMusicInfo.xml", "$LOCALIZE[31305]"),
    ("DialogPictureInfo.xml", "$LOCALIZE[31305]"),
    ("DialogGameControllers.xml", "$LOCALIZE[31331]"),
    ("DialogPVRInfo.xml", "$LOCALIZE[31305]"),
    ("DialogPVRChannelGuide.xml", ""),
    ("DialogPVRChannelManager.xml", ""),
    ("DialogPVRChannelsOSD.xml", ""),
    ("DialogPVRGroupManager.xml", ""),
    ("DialogPVRGuideControls.xml", ""),
    ("DialogPVRGuideSearch.xml", "$LOCALIZE[31104]"),
    ("DialogPVRRadioRDSInfo.xml", ""),
    ("DialogFullScreenInfo.xml", ""),
]:
    write(name, simple_dialog(name, title))

print("dialogs written")
