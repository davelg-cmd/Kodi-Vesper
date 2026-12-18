#!/usr/bin/env python3
"""Static validation of the VESPER skin.

Checks (all automated, report printed and written to docs/validation-report.md):
  * every XML file is well formed
  * addon.xml manifest (id, xbmc.gui version, 1080p 16:9 resource, assets exist)
  * includes resolve, params are declared/supplied, $PARAM/$VAR/$LOCALIZE are defined
  * control IDs are unique per window
  * focus/navigation targets exist in the window
  * every static texture path exists in media/
  * every ActivateWindow target exists (custom window ids or known Kodi windows)
  * language strings exist in de_DE and en_GB and are identical in ID set
  * ZIP layout: exactly one top-level folder skin.vesper, no sources/tools inside
"""
from __future__ import annotations

import re
import sys
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

TEXTURE_TAGS = {
    "texture", "texturefocus", "texturenofocus", "texturebg", "midtexture",
    "texturesliderbackground", "texturesliderbar", "textureslidernib", "textureslidernibfocus",
    "lefttexture", "righttexture", "bordertexture", "imagepath", "icon",
}
DYNAMIC = ("$INFO", "$VAR", "$PARAM", "$ESCINFO")
NAV_ATTRS = ("onleft", "onright", "onup", "ondown", "onback", "oninfo")
KNOWN_WINDOWS = {
    "home", "videos", "videoplaylist", "music", "musicplaylist", "pictures", "programs",
    "settings", "playersettings", "mediasettings", "pvrsettings", "servicesettings", "gamesettings",
    "interfacesettings", "profiles", "systemsettings", "systeminfo", "eventlog", "addonbrowser",
    "filemanager", "filebrowser", "osdsubtitlesettings", "osdaudiosettings", "osdvideosettings",
    "videobookmarks", "videoosd", "musicosd", "visualisation", "slideshow", "skinsettings",
    "fullscreenvideo", "fullscreeninfo", "playerprocessinfo", "subtitle", "fullscreengame",
    "pvr", "pvrguideinfo", "pvrchannelguide", "pvrchannelmanager", "pvrchannelsosd",
    "pvrgroupmanager", "configurescreen", "loginscreen", "lock", "weather", "gameosd",
    "smartplaylisteditor", "smartplaylistrule", "teletext", "pvrsearch", "selectdialog",
}


class Report:
    def __init__(self):
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.stats: dict[str, int] = {}

    def err(self, msg: str):
        self.errors.append(msg)

    def warn(self, msg: str):
        self.warnings.append(msg)

    def count(self, key: str, n: int = 1):
        self.stats[key] = self.stats.get(key, 0) + n


def load_po(path: Path) -> dict[int, str]:
    res = {}
    cur = None
    for line in path.read_text(encoding="utf-8").splitlines():
        m = re.match(r'msgctxt "#(\d+)"', line)
        if m:
            cur = int(m.group(1))
            continue
        if cur is not None and line.startswith("msgstr "):
            res[cur] = line[7:].strip().strip('"')
            cur = None
    return res


class Includes:
    def __init__(self, xml_dir: Path, rep: Report):
        self.xml_dir = xml_dir
        self.rep = rep
        self.defs: dict[str, dict] = {}
        self.files: list[str] = []

    def load(self, name: str = "Includes.xml"):
        if name in self.files:
            return
        self.files.append(name)
        root = ET.parse(self.xml_dir / name).getroot()
        for el in root:
            if el.tag == "include" and el.get("file"):
                self.load(el.get("file"))
            elif el.tag == "include" and el.get("name"):
                params = {}
                body = []
                for ch in el:
                    if ch.tag == "param":
                        params[ch.get("name")] = (ch.text or "").strip()
                    elif ch.tag == "definition":
                        body.extend(list(ch))
                    else:
                        body.append(ch)
                self.defs[el.get("name")] = {"params": params, "body": body}

    def subst(self, text: str, params: dict[str, str]) -> str:
        if text is None:
            return text
        out = text
        for m in re.finditer(r"\$PARAM\[([^\]]+)\]", text):
            key = m.group(1)
            if key in params:
                out = out.replace(f"$PARAM[{key}]", params[key])
        return out

    def expand_children(self, children, out: list, params: dict[str, str], window: str, depth=0):
        if depth > 12:
            self.rep.err(f"{window}: include recursion too deep")
            return
        for el in children:
            if el.tag == "include" and not el.get("file"):
                name = el.get("name") or el.get("content") or (el.text or "").strip()
                if not name:
                    self.rep.err(f"{window}: <include> without name/content")
                    continue
                if name not in self.defs:
                    self.rep.err(f"{window}: unresolved include '{name}'")
                    continue
                d = self.defs[name]
                supplied = {}
                for p in el:
                    if p.tag == "param":
                        supplied[p.get("name")] = self.subst(p.get("value", (p.text or "").strip()), params)
                # param names
                for k, v in supplied.items():
                    if k not in d["params"] and f"$PARAM[{k}]" not in ET.tostring(el, encoding="unicode"):
                        self.rep.err(f"{window}: include '{name}' got unknown param '{k}'")
                merged = dict(params)
                for k, default in d["params"].items():
                    merged[k] = self.subst(default, params)
                merged.update(supplied)
                newels = []
                for bodyel in d["body"]:
                    clone = ET.fromstring(ET.tostring(bodyel, encoding="unicode"))
                    newels.append(clone)
                # substitute params in cloned subtree
                for root in newels:
                    self._subst_tree(root, merged)
                tmp = []
                self.expand_children(newels, tmp, merged, window, depth + 1)
                condattr = el.get("condition")
                if condattr:
                    for t in tmp:
                        inner = t.get("_scope", "")
                        t.set("_scope", f"{condattr} && {inner}" if inner else condattr)
                out.extend(tmp)
            else:
                clone = ET.fromstring(ET.tostring(el, encoding="unicode"))
                self._subst_tree(clone, params)
                # check declarations inside defs already handled; expand children
                kids = list(clone)
                for k in kids:
                    clone.remove(k)
                tmp: list = []
                self.expand_children(kids, tmp, params, window, depth + 1)
                for t in tmp:
                    clone.append(t)
                out.append(clone)

    def _subst_tree(self, el: ET.Element, params: dict[str, str]):
        for k, v in list(el.attrib.items()):
            el.attrib[k] = self.subst(v, params)
        if el.text and "$PARAM[" in el.text:
            el.text = self.subst(el.text, params)
        for ch in el:
            self._subst_tree(ch, params)


def local_text(el) -> str:
    return (el.text or "").strip()


def run(skin: Path, root: Path) -> Report:
    rep = Report()
    xml_dir = skin / "xml"
    media = skin / "media"
    # --- well-formedness
    trees = {}
    files = sorted(list(xml_dir.glob("*.xml")) + [skin / "addon.xml"] + list((skin / "colors").glob("*.xml")) + [skin / "xml" / "Font.xml"])
    for p in files:
        try:
            trees[p] = ET.parse(p).getroot()
            rep.count("xml_files")
        except ET.ParseError as e:
            rep.err(f"{p.name}: XML parse error: {e}")

    # --- touch-target regression checks for primary navigation dialogs/settings
    select_tree = trees.get(xml_dir / "DialogSelect.xml")
    if select_tree is not None:
        select_xml = ET.tostring(select_tree, encoding="unicode")
        if "ListItem.Art(poster)" not in select_xml:
            rep.err("DialogSelect.xml: poster artwork binding is missing")
        if "ListItem.Art(fanart)" not in select_xml:
            rep.err("DialogSelect.xml: focused fanart binding is missing")
        for lst in select_tree.findall(".//control[@type='list']"):
            for layout_name in ("itemlayout", "focusedlayout"):
                layout = lst.find(layout_name)
                if layout is None or int(layout.get("height", "0")) < 72:
                    rep.err(f"DialogSelect.xml: {layout_name} touch row must be at least 72px")
        for control_id in ("5", "7", "8"):
            button = select_tree.find(f".//control[@type='button'][@id='{control_id}']")
            if button is None or int((button.findtext("height") or "0")) < 72:
                rep.err(f"DialogSelect.xml: footer button {control_id} touch target must be at least 72px")

    settings_tree = trees.get(xml_dir / "Includes_Settings.xml")
    if settings_tree is not None:
        settings_list = settings_tree.find(".//control[@type='fixedlist'][@id='8000']")
        if settings_list is not None:
            for layout_name in ("itemlayout", "focusedlayout"):
                layout = settings_list.find(layout_name)
                if layout is None or int(layout.get("height", "0")) < 72:
                    rep.err(f"Includes_Settings.xml: category {layout_name} touch row must be at least 72px")

    # --- strings
    de = load_po(skin / "language" / "resource.language.de_de" / "strings.po")
    en = load_po(skin / "language" / "resource.language.en_gb" / "strings.po")
    if set(de) != set(en):
        rep.err(f"strings: ID sets differ de={len(de)} en={len(en)} diff={sorted(set(de) ^ set(en))[:10]}")
    rep.count("strings", len(de))

    # --- fonts
    font_names = set()
    fonts_root = ET.parse(xml_dir / "Font.xml").getroot()
    for f in fonts_root.iter("font"):
        n = f.findtext("name")
        fn = f.findtext("filename")
        if n:
            font_names.add(n)
        if fn and not (skin / "fonts" / fn).exists():
            rep.err(f"Font.xml: font file missing {fn}")

    # --- includes
    inc = Includes(xml_dir, rep)
    inc.load("Includes.xml")
    rep.count("include_defs", len(inc.defs))
    used_includes = set()

    # --- variables and expressions
    vars_: set[str] = set()
    var_values: dict[str, list[str]] = {}
    var_root = ET.parse(xml_dir / "Variables.xml").getroot()
    for v in var_root.iter("variable"):
        name = v.get("name")
        vars_.add(name)
        var_values[name] = [(val.text or "").strip() for val in v.findall("value")]
    exprs: set[str] = set()
    inc_root = ET.parse(xml_dir / "Includes.xml").getroot()
    for e in inc_root.iter("expression"):
        if e.get("name"):
            exprs.add(e.get("name"))
    rep.count("expressions", len(exprs))


    # every $EXP[...] must name a defined expression
    for xf in sorted(xml_dir.glob("*.xml")):
        raw = xf.read_text(encoding="utf-8")
        for m in re.finditer(r"\$EXP\[([^\]]+)\]", raw):
            if m.group(1) not in exprs:
                rep.err(f"{xf.name}: unknown $EXP[{m.group(1)}]")

    # row content variables may only use verified TMDb Helper routes / local library nodes
    VERIFIED_ROUTES = {
        "trending_week", "now_playing", "popular", "discover", "on_the_air",
        "watch_providers", "search", "dir_multisearch", "sync_inprogress", "sync_nextepisodes",
        "sync_watchlist", "sync_history", "trakt_favorites", "trakt_recommendations",
    }
    LIBRARY_NODES = {
        "library://video/tvshows/inprogressshows.xml",
        "library://video/movies/recentlyaddedmovies.xml",
        "library://video/tvshows/recentlyaddedepisodes.xml",
    }
    for name, values in var_values.items():
        if not name.startswith("RowContent_"):
            continue
        for val in values:
            if not val:
                continue
            if val.startswith("plugin://plugin.video.themoviedb.helper/?info="):
                route = val.split("?info=", 1)[1].split("&", 1)[0]
                if route not in VERIFIED_ROUTES:
                    rep.err(f"Variables.xml: {name} uses unverified route '{route}'")
            elif val.startswith("library://"):
                if val not in LIBRARY_NODES:
                    rep.err(f"Variables.xml: {name} uses unverified library node '{val}'")
            else:
                rep.err(f"Variables.xml: {name} has unexpected source '{val[:40]}'")
        rep.count("row_source_routes", len(values))

    # raw check: skin include references must be a bare name (Kodi reads FirstChild only)
    import re as _re
    for xf in sorted(xml_dir.glob("*.xml")):
        raw = xf.read_text(encoding="utf-8")
        for m in _re.finditer(r"<include\b([^>]*)>([^<]*)</include>", raw):
            attrs, inner = m.group(1), m.group(2)
            if "file=" in attrs:
                continue
            if "<!--" in inner or inner != inner.strip() or " " in inner or "\n" in inner:
                rep.err(f"{xf.name}: include content must be a bare include name: {inner[:40]!r}")

    # --- Light profile: at most 2 active remote rows per deck (rows without the
    #     !$EXP[vesper_leicht] guard). Rows in one slot are mutually exclusive
    #     (e.g. Trakt/not-Trakt), so count guarded slot groups per deck.
    rows_file = xml_dir / "Includes_Rows.xml"
    if rows_file.exists():
        rows_root = ET.parse(rows_file).getroot()
        for deck_el in rows_root.findall("include"):
            deck_name = deck_el.get("name") or ""
            active_slots = set()
            for sub in deck_el.iter("include"):
                params = {p.get("name"): p.get("value", "") for p in sub.findall("param")}
                if "content" not in sub.attrib:
                    continue
                cond = sub.get("condition", "")
                if "vesper_leicht" not in cond:
                    active_slots.add(params.get("id", "?"))
            if len(active_slots) > 2:
                rep.err(f"Includes_Rows.xml: deck '{deck_name}' keeps {len(active_slots)} active remote rows in the Light profile (max 2)")
        rep.count("row_decks", len(rows_root.findall("include")))

    # --- manifest
    addon = ET.parse(skin / "addon.xml").getroot()
    if addon.get("id") != "skin.vesper":
        rep.err("addon.xml: id must be skin.vesper")
    gui = None
    for imp in addon.iter("import"):
        if imp.get("addon") == "xbmc.gui":
            gui = imp.get("version")
    if gui != "5.17.0":
        rep.err(f"addon.xml: xbmc.gui must be 5.17.0 (found {gui})")
    res = addon.find(".//extension[@point='xbmc.gui.skin']/res[@default='true']")
    if res is None or res.get("width") != "1920" or res.get("height") != "1080" or res.get("aspect") != "16:9":
        rep.err("addon.xml: default resolution must be 1920x1080 16:9")
    for asset in addon.iter():
        if asset.tag in ("icon", "fanart", "screenshot", "clearlogo"):
            p = skin / (asset.text or "").strip()
            if not p.exists():
                rep.err(f"addon.xml: asset missing {asset.text}")
    if addon.find(".//assets/icon") is None:
        rep.err("addon.xml: no icon in assets")

    # --- per-window validation
    window_ids = {}
    activate_targets = []
    skin_strings_used = set()
    for p, troot in sorted(trees.items()):
        if p.parent != xml_dir:
            continue
        if p.name in ("Includes.xml", "Includes_Rows.xml", "Includes_Settings.xml", "Variables.xml", "Font.xml"):
            continue
        out: list = []
        inc.expand_children(list(troot), out, {}, p.name)
        # build expanded root wrapper
        exp_root = ET.Element("window")
        for el in out:
            exp_root.append(el)
        if exp_root.get("id"):
            window_ids[exp_root.get("id")] = p.name
        # also window id attr from original
        if troot.get("id"):
            window_ids[troot.get("id")] = p.name
        ids = {}
        nav_targets = []
        textures = []
        localizes = set()
        for el in exp_root.iter():
            cid = el.get("id")
            if cid and el.tag not in ("window",):
                sc = el.get("_scope", "")
                if cid in ids:
                    prev_tag, prev_scope = ids[cid]
                    if sc == prev_scope:
                        rep.err(f"{p.name}: duplicate control id {cid} ({el.tag} / {prev_tag})")
                    else:
                        rep.count("conditional_duplicate_ids")
                else:
                    ids[cid] = (el.tag, sc)
            for attr in NAV_ATTRS:
                v = el.get(attr)
                if v:
                    nav_targets.append((el.tag, attr, v.strip()))
            if el.tag == "pagecontrol" and (el.text or "").strip():
                nav_targets.append((el.tag, "pagecontrol", el.text.strip()))
            for t in el.iter():
                pass
            if el.tag in TEXTURE_TAGS or el.tag == "fallback":
                val = (el.text or "").strip() if el.tag in TEXTURE_TAGS else el.get("fallback", "")
                if el.tag == "texture" and el.get("fallback"):
                    textures.append(el.get("fallback"))
                if val and not any(d in val for d in DYNAMIC) and val not in ("", "noop"):
                    textures.append(val)
            for a in ("texturefocus", "texturenofocus"):
                pass
            txt = (el.text or "")
            for m in re.finditer(r"\$LOCALIZE\[(\d+)\]", txt):
                localizes.add(int(m.group(1)))
            for m in re.finditer(r"\$VAR\[([^\]]+)\]", txt):
                if m.group(1) not in vars_:
                    rep.err(f"{p.name}: unknown $VAR[{m.group(1)}]")
            for m in re.finditer(r"\$INFO\[Skin\.String\(([^)]+)\)", txt):
                skin_strings_used.add(m.group(1))
            for m in re.finditer(r"Skin\.(?:String|SetString|Reset|SetBool|ToggleSetting|HasSetting)\(([A-Za-z0-9_]+)", txt):
                skin_strings_used.add(m.group(1))
        # attribute-level checks (texture/focus/labels are often attributes? we use child tags; also check attributes with $)
        for el in exp_root.iter():
            for a, v in el.attrib.items():
                for m in re.finditer(r"\$LOCALIZE\[(\d+)\]", v):
                    localizes.add(int(m.group(1)))
                for m in re.finditer(r"\$VAR\[([^\]]+)\]", v):
                    if m.group(1) not in vars_:
                        rep.err(f"{p.name}: unknown $VAR[{m.group(1)}] in attribute")
        for lid in sorted(localizes):
            if lid >= 31000 and lid not in de:
                rep.err(f"{p.name}: $LOCALIZE[{lid}] missing in strings.po")
        # nav targets
        for tag, attr, v in nav_targets:
            if v in ("noop", "true", "false"):
                continue
            if v.isdigit():
                if v not in ids:
                    rep.err(f"{p.name}: {attr} target id {v} does not exist in window")
            else:
                for m in re.finditer(r"SetFocus\((\d+)", v):
                    if m.group(1) not in ids:
                        rep.err(f"{p.name}: SetFocus({m.group(1)}) target does not exist")
        # textures
        for tex in textures:
            if tex in ("colors/white.png", "colors/black.png"):
                pass
            path = media / tex
            if not path.exists():
                rep.err(f"{p.name}: texture missing: {tex}")
            else:
                rep.count("texture_refs")
        # fonts used in controls
        for el in exp_root.iter():
            f = el.find("font")
            if f is not None and (f.text or "").strip() and (f.text or "").strip() not in font_names:
                rep.err(f"{p.name}: unknown font '{(f.text or '').strip()}'")
            if el.tag == "font" and (el.text or "").strip() and (el.text or "").strip() not in font_names and el.find("name") is None:
                rep.err(f"{p.name}: unknown font '{(el.text or '').strip()}'")
            for a in ("font",):
                v = el.attrib.get(a)
                if v and v not in font_names:
                    rep.err(f"{p.name}: unknown font attribute '{v}'")
        # ActivateWindow targets
        for m in re.finditer(r"ActivateWindow\(([^,\)]+)", ET.tostring(exp_root, encoding="unicode")):
            activate_targets.append((p.name, m.group(1).strip().strip('"')))

    # --- activation targets
    custom_ids = set(window_ids)
    for wname, tgt in activate_targets:
        if tgt.isdigit():
            if tgt not in custom_ids:
                rep.err(f"{wname}: ActivateWindow({tgt}) custom window id not defined")
        elif tgt.lower() not in KNOWN_WINDOWS:
            rep.err(f"{wname}: ActivateWindow({tgt}) unknown window name")

    # --- includes used vs defined
    for name in inc.defs:
        if name not in ET.tostring(ET.parse(xml_dir / "Includes.xml").getroot(), encoding="unicode") and name not in " ".join(inc.defs):
            pass
    rep.count("windows", len(window_ids))

    # --- zip check
    version = addon.get("version")
    zip_path = root / "dist" / f"skin.vesper-{version}.zip"
    if zip_path.exists():
        with zipfile.ZipFile(zip_path) as z:
            names = z.namelist()
        tops = {n.split("/")[0] for n in names}
        if tops != {"skin.vesper"}:
            rep.err(f"zip: top-level entries must be exactly skin.vesper, found {sorted(tops)[:5]}")
        for n in names:
            if n.endswith((".svg", ".py", ".pyc", ".md", ".zip", ".xcf")) or "/graphics/" in n or "/scripts/" in n:
                rep.err(f"zip: development file must not ship: {n}")
        required = {"skin.vesper/addon.xml", "skin.vesper/xml/Home.xml", "skin.vesper/xml/Includes.xml",
                    "skin.vesper/xml/Font.xml", "skin.vesper/language/resource.language.de_de/strings.po",
                    "skin.vesper/language/resource.language.en_gb/strings.po", "skin.vesper/resources/icon.png"}
        miss = required - set(names)
        if miss:
            rep.err(f"zip: missing required entries {sorted(miss)}")
        rep.count("zip_entries", len(names))
    else:
        rep.warn("zip not built yet — ZIP structure not checked")

    (root / "docs" / "validation-report.json").write_text(
        __import__("json").dumps({"errors": rep.errors, "warnings": rep.warnings, "stats": rep.stats}, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    print(f"validation: {len(rep.errors)} errors, {len(rep.warnings)} warnings; {rep.stats}")
    for e in rep.errors[:40]:
        print("  ERROR:", e)
    for w in rep.warnings[:10]:
        print("  WARN:", w)
    if rep.errors:
        raise SystemExit(1)
    return rep


if __name__ == "__main__":
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent / "skin.vesper",
        Path(__file__).resolve().parent.parent)
