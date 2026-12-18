#!/usr/bin/env python3
"""Generates VESPER's playback windows and remaining system/media windows."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XML = ROOT / "skin.vesper" / "xml"
W = "$VAR[ColorPrimary]"
DIM = "$VAR[ColorDim]"
ACC = 'colordiffuse="$VAR[AccentColor]"'


def write(name, content):
    XML.joinpath(name).write_text(content, encoding="utf-8")


# ---------------------------------------------------------------- Startup
write("Startup.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<window>
	<onload>ReplaceWindow($INFO[System.StartupWindow])</onload>
	<controls />
</window>
''')

# ---------------------------------------------------------------- Generic media window
def media_window(views="50,51,55", header_label="$INFO[Container.FolderName]", extra=""):
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>50</defaultcontrol>
\t<views>{views}</views>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/hero_default.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/scrim_left.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>360</left>
\t\t\t<top>48</top>
\t\t\t<width>24</width>
\t\t\t<height>6</height>
\t\t\t<texture {ACC}>focus/tick.png</texture>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>396</left>
\t\t\t<top>36</top>
\t\t\t<width>1100</width>
\t\t\t<height>44</height>
\t\t\t<font>vesper_h1</font>
\t\t\t<textcolor>{W}</textcolor>
\t\t\t<label>{header_label}</label>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>396</left>
\t\t\t<top>84</top>
\t\t\t<width>1100</width>
\t\t\t<height>44</height>
\t\t\t<font>vesper_body</font>
\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t<label>$INFO[ListItem.Title]</label>
\t\t</control>
\t\t<include>VesperViewList</include>
\t\t<include>VesperViewPoster</include>
\t\t<include>VesperViewWide</include>
\t\t<control type="label">
\t\t\t<left>360</left>
\t\t\t<top>520</top>
\t\t\t<width>1100</width>
\t\t\t<height>60</height>
\t\t\t<font>vesper_h2</font>
\t\t\t<textcolor>$VAR[ColorMute]</textcolor>
\t\t\t<label>$LOCALIZE[31130]</label>
\t\t\t<visible>Integer.IsEqual(Container.NumItems,0) + !Container.IsUpdating</visible>
\t\t</control>
{extra}\t</controls>
</window>
'''


for name in ["AddonBrowser.xml", "MyPrograms.xml", "FileBrowser.xml", "FileManager.xml", "MyPlaylist.xml",
             "MyMusicNav.xml", "MyMusicPlaylistEditor.xml", "MyPics.xml", "MyWeather.xml", "MyFavourites.xml",
             "MyGames.xml", "MyPVRChannels.xml", "MyPVRGuide.xml", "MyPVRRecordings.xml", "MyPVRSearch.xml",
             "MyPVRTimers.xml", "SmartPlaylistEditor.xml", "SmartPlaylistRule.xml", "VideoOSDBookmarks.xml",
             "EventLog.xml", "SettingsProfile.xml"]:
    write(name, media_window())

# ---------------------------------------------------------------- VideoFullScreen
write("VideoFullScreen.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol></defaultcontrol>
\t<controls>
\t\t<control type="group" id="0">
\t\t\t<control type="label" id="10">
\t\t\t\t<left>45</left>
\t\t\t\t<top>15</top>
\t\t\t\t<width>1770</width>
\t\t\t\t<height>100</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<shadowcolor>66000000</shadowcolor>
\t\t\t</control>
\t\t\t<control type="label" id="11">
\t\t\t\t<left>45</left>
\t\t\t\t<top>45</top>
\t\t\t\t<width>1770</width>
\t\t\t\t<height>100</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<shadowcolor>66000000</shadowcolor>
\t\t\t</control>
\t\t\t<control type="label" id="12">
\t\t\t\t<left>45</left>
\t\t\t\t<top>75</top>
\t\t\t\t<width>1770</width>
\t\t\t\t<height>100</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<shadowcolor>66000000</shadowcolor>
\t\t\t</control>
\t\t</control>
\t\t<control type="group" id="1">
\t\t\t<visible>Player.Caching + Integer.IsGreater(Player.CacheLevel,0)</visible>
\t\t\t<centerleft>50%</centerleft>
\t\t\t<centertop>50%</centertop>
\t\t\t<left>-60</left>
\t\t\t<top>-60</top>
\t\t\t<width>120</width>
\t\t\t<height>120</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>120</width>
\t\t\t\t<height>120</height>
\t\t\t\t<texture {ACC}>icons/spinner.png</texture>
\t\t\t\t<animation effect="rotate" center="auto" start="0" end="360" time="1200" loop="true" condition="!Skin.HasSetting(vesper_noanim)">Conditional</animation>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>0</left>
\t\t\t\t<top>124</top>
\t\t\t\t<width>120</width>
\t\t\t\t<height>36</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<align>center</align>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$INFO[Player.CacheLevel]</label>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- DialogSeekBar
write("DialogSeekBar.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<visible>Window.IsActive(fullscreenvideo) | Window.IsActive(visualisation) | Window.IsActive(PlayerControls)</visible>
\t<visible>!Window.IsActive(sliderdialog) | !Window.IsActive(1110)</visible>
\t<controls>
\t\t<control type="group">
\t\t\t<bottom>0</bottom>
\t\t\t<left>0</left>
\t\t\t<width>1920</width>
\t\t\t<height>230</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1920</width>
\t\t\t\t<height>230</height>
\t\t\t\t<texture>backgrounds/scrim_bottom.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>56</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>56</height>
\t\t\t\t<font>vesper_title</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$INFO[VideoPlayer.TVShowTitle]$INFO[Player.Title, – ]$INFO[VideoPlayer.Year]</label>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>110</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<label>$INFO[VideoPlayer.Season]$INFO[VideoPlayer.Episode, · ]$INFO[VideoPlayer.Genre, · ]</label>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<right>70</right>
\t\t\t\t<top>60</top>
\t\t\t\t<width>420</width>
\t\t\t\t<height>50</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t\t<label>$INFO[Player.Time]$INFO[Player.Duration, / ]</label>
\t\t\t</control>
\t\t\t<control type="group">
\t\t\t\t<left>70</left>
\t\t\t\t<top>166</top>
\t\t\t\t<width>1780</width>
\t\t\t\t<height>26</height>
\t\t\t\t<control type="progress">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>7</top>
\t\t\t\t\t<width>100%</width>
\t\t\t\t\t<height>12</height>
\t\t\t\t\t<info>Player.Progress</info>
\t\t\t\t\t<texturebg border="4">progress/bar_bg.png</texturebg>
\t\t\t\t\t<midtexture border="4" {ACC}>progress/bar_fill.png</midtexture>
\t\t\t\t</control>
\t\t\t\t<control type="slider" id="401">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>100%</width>
\t\t\t\t\t<height>26</height>
\t\t\t\t\t<texturesliderbar colordiffuse="00FFFFFF">progress/bar_fill.png</texturesliderbar>
\t\t\t\t\t<textureslidernib {ACC}>focus/focus_line.png</textureslidernib>
\t\t\t\t\t<textureslidernibfocus colordiffuse="{W}">focus/focus_line.png</textureslidernibfocus>
\t\t\t\t\t<visible>Player.SeekEnabled</visible>
\t\t\t\t</control>
\t\t\t</control>
\t\t\t<control type="slider" id="403">
\t\t\t\t<left>70</left>
\t\t\t\t<top>166</top>
\t\t\t\t<width>1780</width>
\t\t\t\t<height>26</height>
\t\t\t\t<texturesliderbar colordiffuse="00FFFFFF">progress/bar_fill.png</texturesliderbar>
\t\t\t\t<textureslidernib {ACC}>focus/focus_line.png</textureslidernib>
\t\t\t\t<textureslidernibfocus colordiffuse="{W}">focus/focus_line.png</textureslidernibfocus>
\t\t\t\t<visible>Player.SeekEnabled + Player.ChannelPreviewActive</visible>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- VideoOSD
osd_btn = lambda i, icon, onclick, extra="": f'''\t\t\t\t\t<control type="button" id="{i}">
\t\t\t\t\t\t<width>76</width>
\t\t\t\t\t\t<height>76</height>
\t\t\t\t\t\t<align>center</align>
\t\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t\t<label></label>
\t\t\t\t\t\t<onclick>{onclick}</onclick>{extra}
\t\t\t\t\t</control>
\t\t\t\t\t<control type="image">
\t\t\t\t\t\t<left>16</left>
\t\t\t\t\t\t<top>16</top>
\t\t\t\t\t\t<width>44</width>
\t\t\t\t\t\t<height>44</height>
\t\t\t\t\t\t<texture colordiffuse="{W}">{icon}</texture>
\t\t\t\t\t</control>
'''
write("VideoOSD.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol always="true">602</defaultcontrol>
\t<controls>
\t\t<control type="button">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>100%</width>
\t\t\t<bottom>300</bottom>
\t\t\t<texturefocus />
\t\t\t<texturenofocus />
\t\t\t<onclick>Action(close)</onclick>
\t\t</control>
\t\t<control type="group">
\t\t\t<bottom>0</bottom>
\t\t\t<left>0</left>
\t\t\t<width>1920</width>
\t\t\t<height>300</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1920</width>
\t\t\t\t<height>300</height>
\t\t\t\t<texture>backgrounds/scrim_bottom.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>60</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>54</height>
\t\t\t\t<font>vesper_title</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$INFO[VideoPlayer.TVShowTitle]$INFO[Player.Title, – ]$INFO[VideoPlayer.Year]</label>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>116</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>38</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<label>$INFO[VideoPlayer.Season]$INFO[VideoPlayer.Episode, · ]$INFO[Player.Time, · ]</label>
\t\t\t</control>
\t\t\t<control type="grouplist" id="201">
\t\t\t\t<left>70</left>
\t\t\t\t<top>190</top>
\t\t\t\t<width>1780</width>
\t\t\t\t<height>84</height>
\t\t\t\t<orientation>horizontal</orientation>
\t\t\t\t<itemgap>10</itemgap>
\t\t\t\t<onup>noop</onup>
\t\t\t\t<ondown>noop</ondown>
\t\t\t\t<control type="button" id="601">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Rewind)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="602">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Play)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="603">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Stop)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="606">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Forward)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="610">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>Dialog.Close(VideoOSD)</onclick>
\t\t\t\t\t<onclick>ActivateWindow(osdsubtitlesettings)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="611">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>Dialog.Close(VideoOSD)</onclick>
\t\t\t\t\t<onclick>ActivateWindow(osdaudiosettings)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="612">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(ShowVideoMenu)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="613">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>Dialog.Close(VideoOSD)</onclick>
\t\t\t\t\t<onclick>ActivateWindow(videobookmarks)</onclick>
\t\t\t\t</control>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>196</top>
\t\t\t\t<width>900</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<label>$LOCALIZE[31300]: $INFO[Player.SubtitlesLanguage]  $LOCALIZE[31301]: $INFO[Player.AudioLanguage]</label>
\t\t\t\t<visible>false</visible>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- PlayerControls
write("PlayerControls.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol always="true">201</defaultcontrol>
\t<visible>Player.HasMedia + !Window.IsActive(FullscreenVideo) + !Window.IsActive(Visualisation)</visible>
\t<controls>
\t\t<control type="group">
\t\t\t<centerleft>50%</centerleft>
\t\t\t<top>60</top>
\t\t\t<left>-560</left>
\t\t\t<width>1120</width>
\t\t\t<height>220</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1120</width>
\t\t\t\t<height>220</height>
\t\t\t\t<texture border="30">dialogs/dialog_bg.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>36</left>
\t\t\t\t<top>24</top>
\t\t\t\t<width>1040</width>
\t\t\t\t<height>44</height>
\t\t\t\t<font>vesper_h2</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$INFO[Player.Title]</label>
\t\t\t</control>
\t\t\t<control type="grouplist" id="201">
\t\t\t\t<left>36</left>
\t\t\t\t<top>96</top>
\t\t\t\t<width>1040</width>
\t\t\t\t<height>84</height>
\t\t\t\t<orientation>horizontal</orientation>
\t\t\t\t<itemgap>12</itemgap>
\t\t\t\t<control type="button" id="600">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Previous)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="602">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Play)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="603">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Stop)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="605">
\t\t\t\t\t<width>76</width>
\t\t\t\t\t<height>76</height>
\t\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t\t<onclick>PlayerControl(Next)</onclick>
\t\t\t\t</control>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<right>36</right>
\t\t\t\t<top>30</top>
\t\t\t\t<width>420</width>
\t\t\t\t<height>40</height>
\t\t\t\t<font>vesper_small</font>
\t\t\t\t<textcolor>{DIM}</textcolor>
\t\t\t\t<align>right</align>
\t\t\t\t<label>$INFO[Player.Time]$INFO[Player.Duration, / ]</label>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- Settings hub (system settings)
write("Settings.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>9000</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/hero_default.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/scrim_left.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>360</left>
\t\t\t<top>48</top>
\t\t\t<width>24</width>
\t\t\t<height>6</height>
\t\t\t<texture {ACC}>focus/tick.png</texture>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>396</left>
\t\t\t<top>34</top>
\t\t\t<width>1100</width>
\t\t\t<height>52</height>
\t\t\t<font>vesper_h1</font>
\t\t\t<textcolor>{W}</textcolor>
\t\t\t<label>$LOCALIZE[10004]</label>
\t\t</control>
\t\t<control type="grouplist" id="9000">
\t\t\t<left>360</left>
\t\t\t<top>120</top>
\t\t\t<width>1484</width>
\t\t\t<height>300</height>
\t\t\t<orientation>horizontal</orientation>
\t\t\t<itemgap>16</itemgap>
\t\t\t<control type="button" id="9001">
\t\t\t\t<width>356</width>
\t\t\t\t<height>96</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[10003]</label>
\t\t\t\t<onclick>ActivateWindow(filemanager)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9002">
\t\t\t\t<width>356</width>
\t\t\t\t<height>96</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[24001]</label>
\t\t\t\t<onclick>ActivateWindow(addonbrowser)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9003">
\t\t\t\t<width>356</width>
\t\t\t\t<height>96</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[13000]</label>
\t\t\t\t<onclick>ActivateWindow(systeminfo)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9004">
\t\t\t\t<width>356</width>
\t\t\t\t<height>96</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<align>center</align>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31380]</label>
\t\t\t\t<onclick>ActivateWindow(eventlog)</onclick>
\t\t\t</control>
\t\t</control>
\t\t<control type="grouplist" id="9010">
\t\t\t<left>360</left>
\t\t\t<top>260</top>
\t\t\t<width>1484</width>
\t\t\t<height>760</height>
\t\t\t<orientation>vertical</orientation>
\t\t\t<itemgap>8</itemgap>
\t\t\t<onleft>noop</onleft>
\t\t\t<onright>noop</onright>
\t\t\t<control type="button" id="9011">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[14200]</label>
\t\t\t\t<onclick>ActivateWindow(PlayerSettings)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9012">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[14211]</label>
\t\t\t\t<onclick>ActivateWindow(MediaSettings)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9013">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[14204]</label>
\t\t\t\t<onclick>ActivateWindow(PVRSettings)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9014">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[14206]</label>
\t\t\t\t<onclick>ActivateWindow(InterfaceSettings)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9015">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[13200]</label>
\t\t\t\t<onclick>ActivateWindow(Profiles)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9016">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<focusedcolor>{W}</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[13000]</label>
\t\t\t\t<onclick>ActivateWindow(SystemSettings)</onclick>
\t\t\t</control>
\t\t\t<control type="button" id="9017">
\t\t\t\t<width>1484</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body_medium</font>
\t\t\t\t<textcolor>$VAR[AccentColor]</textcolor>
\t\t\t\t<focusedcolor>$VAR[AccentColor]</focusedcolor>
\t\t\t\t<textoffsetx>24</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>
\t\t\t\t<label>$LOCALIZE[31106] VESPER</label>
\t\t\t\t<onclick>ActivateWindow(1105)</onclick>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- SettingsCategory
CATS = '''\t\t\t<control type="grouplist" id="3">
\t\t\t\t<left>60</left>
\t\t\t\t<top>140</top>
\t\t\t\t<width>380</width>
\t\t\t\t<height>820</height>
\t\t\t\t<usecontrolcoords>true</usecontrolcoords>
\t\t\t\t<onleft>5</onleft>
\t\t\t\t<onright>5</onright>
\t\t\t\t<onup>3</onup>
\t\t\t\t<ondown>3</ondown>
\t\t\t</control>
\t\t\t<control type="button" id="10">
\t\t\t\t<description>Default Category Button</description>
\t\t\t\t<left>60</left>
\t\t\t\t<height>72</height>
\t\t\t\t<width>380</width>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<aligny>center</aligny>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>$VAR[ColorPrimary]</focusedcolor>
\t\t\t\t<texturefocus border="20" colordiffuse="$VAR[AccentColor]">buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus />
\t\t\t</control>
'''
def setting_template(i, kind, extra=""):
    if kind == "label":
        return f'''\t\t\t<control type="label" id="{i}">
\t\t\t\t<left>480</left>
\t\t\t\t<width>1300</width>
\t\t\t\t<height>52</height>
\t\t\t\t<font>vesper_small_medium</font>
\t\t\t\t<textcolor>$VAR[ColorDim]</textcolor>
\t\t\t\t<aligny>center</aligny>
\t\t\t</control>
'''
    tag = {"button": "button", "radio": "radiobutton", "spin": "spincontrolex", "slider": "sliderex", "edit": "edit", "color": "colorbutton"}[kind]
    radio_extra = ""
    if kind == "radio":
        radio_extra = f'''
\t\t\t\t<radioposx>14</radioposx>
\t\t\t\t<radiowidth>30</radiowidth>
\t\t\t\t<radioheight>30</radioheight>
\t\t\t\t<textoffsetx>60</textoffsetx>
\t\t\t\t<textureradioonfocus {ACC}>icons/radio_on.png</textureradioonfocus>
\t\t\t\t<textureradioonnofocus {ACC}>icons/radio_on.png</textureradioonnofocus>
\t\t\t\t<textureradioofffocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradioofffocus>
\t\t\t\t<textureradiooffnofocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradiooffnofocus>'''
    return f'''\t\t\t<control type="{tag}" id="{i}">
\t\t\t\t<left>480</left>
\t\t\t\t<top>140</top>
\t\t\t\t<width>1300</width>
\t\t\t\t<height>72</height>
\t\t\t\t<font>vesper_body</font>
\t\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t\t<focusedcolor>$VAR[ColorPrimary]</focusedcolor>
\t\t\t\t<textoffsetx>20</textoffsetx>
\t\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t\t<texturenofocus border="20">buttons/btn_nofocus.png</texturenofocus>{radio_extra}
\t\t\t</control>
'''
write("SettingsCategory.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>3</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/hero_default.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/scrim_left.png</texture>
\t\t</control>
\t\t<control type="label" id="2">
\t\t\t<visible>false</visible>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>60</left>
\t\t\t<top>48</top>
\t\t\t<width>1000</width>
\t\t\t<height>56</height>
\t\t\t<font>vesper_h1</font>
\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t<label>$LOCALIZE[5]$INFO[Control.GetLabel(2), / ]</label>
\t\t</control>
{CATS}
\t\t<control type="grouplist" id="5">
\t\t\t<left>480</left>
\t\t\t<top>140</top>
\t\t\t<width>1380</width>
\t\t\t<height>800</height>
\t\t\t<pagecontrol>60</pagecontrol>
\t\t\t<onleft>3</onleft>
\t\t\t<onright>60</onright>
\t\t\t<onup>5</onup>
\t\t\t<ondown>5</ondown>
\t\t</control>
\t\t<control type="scrollbar" id="60">
\t\t\t<right>30</right>
\t\t\t<top>140</top>
\t\t\t<width>14</width>
\t\t\t<bottom>140</bottom>
\t\t\t<orientation>vertical</orientation>
\t\t\t<texturesliderbackground>progress/scroll_bg.png</texturesliderbackground>
\t\t\t<texturesliderbar {ACC}>progress/scroll_bar.png</texturesliderbar>
\t\t\t<textureslidernib />
\t\t\t<textureslidernibfocus />
\t\t</control>
\t\t<control type="textbox" id="6">
\t\t\t<left>480</left>
\t\t\t<bottom>30</bottom>
\t\t\t<width>1300</width>
\t\t\t<height>96</height>
\t\t\t<font>vesper_small</font>
\t\t\t<textcolor>$VAR[ColorDim]</textcolor>
\t\t\t<autoscroll time="3000" delay="5000" repeat="5000">true</autoscroll>
\t\t</control>
\t\t<control type="radiobutton" id="20">
\t\t\t<left>60</left>
\t\t\t<bottom>60</bottom>
\t\t\t<width>380</width>
\t\t\t<height>72</height>
\t\t\t<font>vesper_small_medium</font>
\t\t\t<textcolor>$VAR[ColorPrimary]</textcolor>
\t\t\t<focusedcolor>$VAR[ColorPrimary]</focusedcolor>
\t\t\t<textoffsetx>60</textoffsetx>
\t\t\t<onclick>SettingsLevelChange</onclick>
\t\t\t<texturefocus border="20" {ACC}>buttons/btn_focus.png</texturefocus>
\t\t\t<texturenofocus />
\t\t\t<radioposx>12</radioposx>
\t\t\t<radiowidth>30</radiowidth>
\t\t\t<radioheight>30</radioheight>
\t\t\t<textureradioonfocus {ACC}>icons/radio_on.png</textureradioonfocus>
\t\t\t<textureradioonnofocus {ACC}>icons/radio_on.png</textureradioonnofocus>
\t\t\t<textureradioofffocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradioofffocus>
\t\t\t<textureradiooffnofocus colordiffuse="$VAR[ColorMute]">icons/radio_off.png</textureradiooffnofocus>
\t\t</control>
{setting_template(7, "button")}{setting_template(8, "radio")}{setting_template(9, "spin")}{setting_template(12, "edit")}{setting_template(13, "slider")}{setting_template(15, "color")}
\t\t<control type="image" id="11">
\t\t\t<left>480</left>
\t\t\t<width>1300</width>
\t\t\t<height>2</height>
\t\t\t<texture colordiffuse="$VAR[ColorLine]">colors/white.png</texture>
\t\t</control>
{setting_template(14, "label")}
\t</controls>
</window>
''')

# ---------------------------------------------------------------- SettingsSystemInfo
write("SettingsSystemInfo.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>9000</defaultcontrol>
\t<backgroundcolor>background</backgroundcolor>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/hero_default.png</texture>
\t\t</control>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/scrim_left.png</texture>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>360</left>
\t\t\t<top>40</top>
\t\t\t<width>1200</width>
\t\t\t<height>56</height>
\t\t\t<font>vesper_h1</font>
\t\t\t<textcolor>{W}</textcolor>
\t\t\t<label>$LOCALIZE[13000]</label>
\t\t</control>
\t\t<control type="textbox">
\t\t\t<left>360</left>
\t\t\t<top>130</top>
\t\t\t<width>1400</width>
\t\t\t<height>800</height>
\t\t\t<font>vesper_body</font>
\t\t\t<textcolor>{W}</textcolor>
\t\t\t<label>$INFO[System.BuildVersion]$INFO[System.BuildDate,[CR]]$INFO[System.FriendlyName,[CR]]$INFO[System.ScreenResolution,[CR]]$INFO[System.TotalUptime,[CR]]$INFO[System.FreeMemory,[CR]]$INFO[System.Memory(used.percent),[CR]]</label>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- Screen calibration
write("SettingsScreenCalibration.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol>8</defaultcontrol>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/hero_default.png</texture>
\t\t</control>
\t\t<control type="mover" id="8">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>128</width>
\t\t\t<height>128</height>
\t\t\t<texturefocus {ACC}>calibrate/cal_tl.png</texturefocus>
\t\t\t<texturenofocus>calibrate/cal_tl.png</texturenofocus>
\t\t\t<movingspeed acceleration="180" maxvelocity="300" resettimeout="200" delta="1">
\t\t\t\t<eventconfig type="up" />
\t\t\t\t<eventconfig type="down" />
\t\t\t\t<eventconfig type="left" />
\t\t\t\t<eventconfig type="right" />
\t\t\t</movingspeed>
\t\t</control>
\t\t<control type="mover" id="9">
\t\t\t<left>1680</left>
\t\t\t<top>840</top>
\t\t\t<width>128</width>
\t\t\t<height>128</height>
\t\t\t<texturefocus {ACC}>calibrate/cal_br.png</texturefocus>
\t\t\t<texturenofocus>calibrate/cal_br.png</texturenofocus>
\t\t\t<movingspeed acceleration="180" maxvelocity="300" resettimeout="200" delta="1">
\t\t\t\t<eventconfig type="up" />
\t\t\t\t<eventconfig type="down" />
\t\t\t\t<eventconfig type="left" />
\t\t\t\t<eventconfig type="right" />
\t\t\t</movingspeed>
\t\t</control>
\t\t<control type="resize" id="11">
\t\t\t<left>0</left>
\t\t\t<top>390</top>
\t\t\t<width>500</width>
\t\t\t<height>500</height>
\t\t\t<texturefocus {ACC}>calibrate/cal_ratio.png</texturefocus>
\t\t\t<texturenofocus>calibrate/cal_ratio.png</texturenofocus>
\t\t\t<movingspeed acceleration="140" maxvelocity="300" resettimeout="180" delta="1">
\t\t\t\t<eventconfig type="left" />
\t\t\t\t<eventconfig type="right" />
\t\t\t</movingspeed>
\t\t</control>
\t\t<control type="mover" id="10">
\t\t\t<left>700</left>
\t\t\t<top>760</top>
\t\t\t<width>380</width>
\t\t\t<height>90</height>
\t\t\t<texturefocus {ACC}>calibrate/cal_sub.png</texturefocus>
\t\t\t<texturenofocus>calibrate/cal_sub.png</texturenofocus>
\t\t\t<movingspeed acceleration="180" maxvelocity="300" resettimeout="200" delta="1">
\t\t\t\t<eventconfig type="up" />
\t\t\t\t<eventconfig type="down" />
\t\t\t</movingspeed>
\t\t</control>
\t\t<control type="mover" id="12">
\t\t\t<left>0</left>
\t\t\t<top>900</top>
\t\t\t<width>100</width>
\t\t\t<height>100</height>
\t\t\t<texturefocus {ACC}>calibrate/reset.png</texturefocus>
\t\t\t<texturenofocus>calibrate/reset.png</texturenofocus>
\t\t</control>
\t\t<control type="label">
\t\t\t<left>0</left>
\t\t\t<top>10</top>
\t\t\t<width>100%</width>
\t\t\t<align>center</align>
\t\t\t<label>$LOCALIZE[214]</label>
\t\t\t<font>vesper_h1</font>
\t\t\t<shadowcolor>FF000000</shadowcolor>
\t\t</control>
\t\t<control type="label" id="2">
\t\t\t<left>0</left>
\t\t\t<top>60</top>
\t\t\t<width>100%</width>
\t\t\t<align>center</align>
\t\t\t<font>vesper_small</font>
\t\t\t<shadowcolor>FF000000</shadowcolor>
\t\t</control>
\t\t<control type="label" id="3">
\t\t\t<left>0</left>
\t\t\t<top>110</top>
\t\t\t<width>100%</width>
\t\t\t<align>center</align>
\t\t\t<font>vesper_body</font>
\t\t\t<shadowcolor>FF000000</shadowcolor>
\t\t</control>
\t\t<control type="label" id="4">
\t\t\t<left>0</left>
\t\t\t<top>210</top>
\t\t\t<width>100%</width>
\t\t\t<align>center</align>
\t\t\t<font>vesper_h2</font>
\t\t\t<shadowcolor>FF000000</shadowcolor>
\t\t</control>
\t</controls>
</window>
''')

# ---------------------------------------------------------------- Login, Slideshow, MusicOSD, Visualisation, GameOSD, Pointer
write("LoginScreen.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="image">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<texture>backgrounds/splash.png</texture>
\t\t</control>
\t\t<control type="panel" id="50">
\t\t\t<left>660</left>
\t\t\t<top>300</top>
\t\t\t<width>600</width>
\t\t\t<height>420</height>
\t\t\t<orientation>vertical</orientation>
\t\t\t<itemlayout width="600" height="100">
\t\t\t\t<control type="image">
\t\t\t\t\t<left>10</left>
\t\t\t\t\t<top>10</top>
\t\t\t\t\t<width>80</width>
\t\t\t\t\t<height>80</height>
\t\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t\t<texture fallback="placeholder/avatar.png">$INFO[ListItem.Thumb]</texture>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>110</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>480</width>
\t\t\t\t\t<height>100</height>
\t\t\t\t\t<font>vesper_h2</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t</control>
\t\t\t</itemlayout>
\t\t\t<focusedlayout width="600" height="100">
\t\t\t\t<control type="image">
\t\t\t\t\t<left>0</left>
\t\t\t\t\t<top>4</top>
\t\t\t\t\t<width>600</width>
\t\t\t\t\t<height>92</height>
\t\t\t\t\t<texture border="20" {ACC}>buttons/btn_focus.png</texture>
\t\t\t\t</control>
\t\t\t\t<control type="image">
\t\t\t\t\t<left>10</left>
\t\t\t\t\t<top>10</top>
\t\t\t\t\t<width>80</width>
\t\t\t\t\t<height>80</height>
\t\t\t\t\t<aspectratio>keep</aspectratio>
\t\t\t\t\t<texture fallback="placeholder/avatar.png">$INFO[ListItem.Thumb]</texture>
\t\t\t\t</control>
\t\t\t\t<control type="label">
\t\t\t\t\t<left>110</left>
\t\t\t\t\t<top>0</top>
\t\t\t\t\t<width>480</width>
\t\t\t\t\t<height>100</height>
\t\t\t\t\t<font>vesper_h2</font>
\t\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t\t<aligny>center</aligny>
\t\t\t\t\t<label>$INFO[ListItem.Label]</label>
\t\t\t\t</control>
\t\t\t</focusedlayout>
\t\t</control>
\t</controls>
</window>
''')
write("SlideShow.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="image" id="1">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t\t<aspectratio>keep</aspectratio>
\t\t</control>
\t</controls>
</window>
''')
write("MusicOSD.xml", f'''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<defaultcontrol always="true">602</defaultcontrol>
\t<controls>
\t\t<control type="button">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>100%</width>
\t\t\t<bottom>300</bottom>
\t\t\t<texturefocus />
\t\t\t<texturenofocus />
\t\t\t<onclick>Action(close)</onclick>
\t\t</control>
\t\t<control type="group">
\t\t\t<bottom>0</bottom>
\t\t\t<left>0</left>
\t\t\t<width>1920</width>
\t\t\t<height>260</height>
\t\t\t<control type="image">
\t\t\t\t<left>0</left>
\t\t\t\t<top>0</top>
\t\t\t\t<width>1920</width>
\t\t\t\t<height>260</height>
\t\t\t\t<texture>backgrounds/scrim_bottom.png</texture>
\t\t\t</control>
\t\t\t<control type="label">
\t\t\t\t<left>70</left>
\t\t\t\t<top>80</top>
\t\t\t\t<width>1200</width>
\t\t\t\t<height>50</height>
\t\t\t\t<font>vesper_title</font>
\t\t\t\t<textcolor>{W}</textcolor>
\t\t\t\t<label>$INFO[MusicPlayer.Title]$INFO[MusicPlayer.Artist, – ]</label>
\t\t\t</control>
\t\t\t<control type="grouplist" id="201">
\t\t\t\t<left>70</left>
\t\t\t\t<top>160</top>
\t\t\t\t<width>900</width>
\t\t\t\t<height>80</height>
\t\t\t\t<orientation>horizontal</orientation>
\t\t\t\t<itemgap>10</itemgap>
\t\t\t\t<control type="button" id="600">
\t\t\t\t\t<width>72</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<onclick>PlayerControl(Previous)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="602">
\t\t\t\t\t<width>72</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<onclick>PlayerControl(Play)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="603">
\t\t\t\t\t<width>72</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<onclick>PlayerControl(Stop)</onclick>
\t\t\t\t</control>
\t\t\t\t<control type="button" id="605">
\t\t\t\t\t<width>72</width>
\t\t\t\t\t<height>72</height>
\t\t\t\t\t<onclick>PlayerControl(Next)</onclick>
\t\t\t\t</control>
\t\t\t</control>
\t\t</control>
\t</controls>
</window>
''')
write("MusicVisualisation.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="visualisation" id="2">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>1920</width>
\t\t\t<height>1080</height>
\t\t</control>
\t</controls>
</window>
''')
write("GameOSD.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="label" id="1">
\t\t\t<left>40</left>
\t\t\t<top>40</top>
\t\t\t<width>800</width>
\t\t\t<height>60</height>
\t\t\t<font>vesper_body</font>
\t\t</control>
\t</controls>
</window>
''')
write("Pointer.xml", '''<?xml version="1.0" encoding="UTF-8"?>
<window>
\t<controls>
\t\t<control type="image" id="1">
\t\t\t<left>0</left>
\t\t\t<top>0</top>
\t\t\t<width>32</width>
\t\t\t<height>32</height>
\t\t\t<texture colordiffuse="FFFFFFFF">icons/chevron-right.png</texture>
\t\t</control>
\t</controls>
</window>
''')

print("windows written")
