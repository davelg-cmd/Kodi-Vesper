#!/usr/bin/env python3
"""VESPER skin build script.

Reproducible build:
  1. renders every PNG texture from the hand-authored SVG sources in graphics/src/
     (icons -> media/icons/*.png at 96x96, assets -> media/... at their target size)
  2. writes derived add-on assets (resources/icon.png, resources/fanart.jpg)
  3. validates the skin (build/validate.py)
  4. packages dist/skin.vesper-<version>.zip with exactly one top-level folder

Requires: rsvg-convert, Pillow, the bundled Noto Sans fonts (graphics/src/svg text).
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIN = ROOT / "skin.vesper"
ICON_SRC = ROOT / "graphics" / "src" / "icons"
SVG_SRC = ROOT / "graphics" / "src" / "svg"
MEDIA = SKIN / "media"

# icon name -> output relative path under media/ and pixel size
ICONS = {
    "nav-home": ("icons/nav-home.png", 96),
    "nav-movies": ("icons/nav-movies.png", 96),
    "nav-shows": ("icons/nav-shows.png", 96),
    "nav-providers": ("icons/nav-providers.png", 96),
    "nav-search": ("icons/nav-search.png", 96),
    "nav-mylist": ("icons/nav-mylist.png", 96),
    "nav-settings": ("icons/nav-settings.png", 96),
    "play": ("icons/play.png", 96),
    "pause": ("icons/pause.png", 96),
    "stop": ("icons/stop.png", 96),
    "skip-next": ("icons/skip-next.png", 96),
    "skip-prev": ("icons/skip-prev.png", 96),
    "rewind": ("icons/rewind.png", 96),
    "forward": ("icons/forward.png", 96),
    "subtitles": ("icons/subtitles.png", 96),
    "audio": ("icons/audio.png", 96),
    "account": ("icons/account.png", 96),
    "progress": ("icons/progress.png", 96),
    "error": ("icons/error.png", 96),
    "offline": ("icons/offline.png", 96),
    "favorite": ("icons/favorite.png", 96),
    "add": ("icons/add.png", 96),
    "check": ("icons/check.png", 96),
    "close": ("icons/close.png", 96),
    "info": ("icons/info.png", 96),
    "trailer": ("icons/trailer.png", 96),
    "similar": ("icons/similar.png", 96),
    "season": ("icons/season.png", 96),
    "clock": ("icons/clock.png", 96),
    "star": ("icons/star.png", 96),
    "lock": ("icons/lock.png", 96),
    "external": ("icons/external.png", 96),
    "chevron-left": ("icons/chevron-left.png", 96),
    "chevron-right": ("icons/chevron-right.png", 96),
    "chevron-down": ("icons/chevron-down.png", 96),
    "chevron-up": ("icons/chevron-up.png", 96),
    "spinner": ("icons/spinner.png", 96),
    "movie": ("icons/movie.png", 96),
    "series": ("icons/series.png", 96),
    "episode": ("icons/episode.png", 96),
    "radio_off": ("icons/radio_off.png", 64),
    "radio_on": ("icons/radio_on.png", 64),
}

# svg asset -> list of (output relative path, width)
ASSETS = {
    "focus_frame.svg": [("focus/focus_frame.png", 120)],
    "focus_inner.svg": [("focus/focus_inner.png", 120)],
    "btn_focus.svg": [("buttons/btn_focus.png", 120)],
    "btn_nofocus.svg": [("buttons/btn_nofocus.png", 120)],
    "focus_line.svg": [("focus/focus_line.png", 12)],
    "dialog_bg.svg": [("dialogs/dialog_bg.png", 160)],
    "badge_bg.svg": [("badges/badge_bg.png", 96)],
    "poster_frame.svg": [("frames/poster_frame.png", 120)],
    "bar_bg.svg": [("progress/bar_bg.png", 64)],
    "bar_fill.svg": [("progress/bar_fill.png", 64)],
    "scroll_bg.svg": [("progress/scroll_bg.png", 24)],
    "scroll_bar.svg": [("progress/scroll_bar.png", 24)],
    "poster_placeholder.svg": [("placeholder/poster.png", 500), ("placeholder/poster_light.png", 250)],
    "landscape_placeholder.svg": [("placeholder/landscape.png", 800), ("placeholder/landscape_light.png", 400)],
    "episode_placeholder.svg": [("placeholder/episode.png", 400)],
    "fanart_default.svg": [("backgrounds/fanart_default.png", 1920)],
    "hero_default.svg": [("backgrounds/hero_default.png", 1920)],
    "splash.svg": [("backgrounds/splash.png", 1920)],
    "wordmark.svg": [("branding/wordmark.png", 1400)],
    "brand_mark.svg": [("branding/mark.png", 96)],
    "avatar_placeholder.svg": [("placeholder/avatar.png", 200)],
    "scrim_left.svg": [("backgrounds/scrim_left.png", 1920)],
    "scrim_bottom.svg": [("backgrounds/scrim_bottom.png", 1920)],
    "focus_underline.svg": [("focus/focus_underline.png", 200)],
    "white.svg": [("colors/white.png", 16)],
    "panel_bg.svg": [("backgrounds/panel_bg.png", 64)],
    "tick.svg": [("focus/tick.png", 32)],
    "cal_tl.svg": [("calibrate/cal_tl.png", 128)],
    "cal_br.svg": [("calibrate/cal_br.png", 128)],
    "cal_ratio.svg": [("calibrate/cal_ratio.png", 500)],
    "cal_sub.svg": [("calibrate/cal_sub.png", 380)],
    "cal_reset.svg": [("calibrate/reset.png", 100)],
}


def addon_version() -> str:
    import xml.etree.ElementTree as ET

    return ET.parse(SKIN / "addon.xml").getroot().get("version", "0.0.0")


def fontconfig_env(tmp: Path) -> dict:
    conf = tmp / "fonts.conf"
    conf.write_text(
        '<?xml version="1.0"?>\n<!DOCTYPE fontconfig SYSTEM "fonts.dtd">\n'
        "<fontconfig>\n"
        f"  <dir>{SKIN / 'fonts'}</dir>\n"
        "  <dir>/usr/share/fonts</dir>\n"
        f"  <cachedir>{tmp / 'cache'}</cachedir>\n"
        "</fontconfig>\n",
        encoding="utf-8",
    )
    env = dict(os.environ)
    env["FONTCONFIG_FILE"] = str(conf)
    return env


def render(svg: Path, out: Path, width: int, env: dict) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(
        ["rsvg-convert", "-w", str(width), "-o", str(out), str(svg)],
        check=True,
        env=env,
    )


def build_textures(tmp: Path) -> list[str]:
    env = fontconfig_env(tmp)
    built = []
    for name, (rel, size) in ICONS.items():
        src = ICON_SRC / f"{name}.svg"
        if not src.exists():
            raise SystemExit(f"missing icon source: {src}")
        render(src, MEDIA / rel, size, env)
        built.append(rel)
    for svg, targets in ASSETS.items():
        src = SVG_SRC / svg
        if not src.exists():
            raise SystemExit(f"missing svg source: {src}")
        for rel, width in targets:
            render(src, MEDIA / rel, width, env)
            built.append(rel)

    # derived add-on assets (JPG for fanart, PNG icon)
    from PIL import Image

    res = SKIN / "resources"
    res.mkdir(parents=True, exist_ok=True)
    render(SVG_SRC / "icon.svg", res / "icon.png", 512, env)
    render(SVG_SRC / "hero_default.svg", tmp / "fanart.png", 1920, env)
    Image.open(tmp / "fanart.png").convert("RGB").save(res / "fanart.jpg", quality=90)
    # splash at skin root (Kodi shows media/splash.png during startup if present)
    shutil.copyfile(MEDIA / "backgrounds" / "splash.png", MEDIA / "splash.png")
    built.append("resources/icon.png")
    built.append("resources/fanart.jpg")
    return built


def validate_only() -> None:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import validate

    validate.run(SKIN, ROOT)


def package(tmp: Path) -> Path:
    version = addon_version()
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    out = dist / f"skin.vesper-{version}.zip"
    if out.exists():
        out.unlink()
    skip_ext = {".pyc"}
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in sorted(SKIN.rglob("*")):
            if path.is_dir():
                continue
            if path.suffix in skip_ext or path.name.startswith("."):
                continue
            arc = Path("skin.vesper") / path.relative_to(SKIN)
            z.write(path, arc.as_posix())
    return out


def generate_xml() -> None:
    """Regenerate the XML sources from the committed generator scripts.

    Running `python3 build/build.py` alone is therefore a complete,
    reproducible build (pages, settings, dialogs, windows, textures,
    validation report and ZIP).
    """
    for script in ("gen_pages.py", "gen_settings.py", "gen_dialogs.py", "gen_windows.py"):
        subprocess.run([sys.executable, str(Path(__file__).resolve().parent / script)], check=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--no-gen", action="store_true", help="skip XML generator scripts")
    ap.add_argument("--no-textures", action="store_true", help="skip SVG rendering")
    ap.add_argument("--no-validate", action="store_true", help="skip validation")
    ap.add_argument("--no-package", action="store_true", help="skip ZIP packaging")
    args = ap.parse_args()

    if not args.no_gen:
        generate_xml()
        print("xml: generators run (pages, settings, dialogs, windows)")

    with tempfile.TemporaryDirectory(prefix="vesper-build-") as td:
        tmp = Path(td)
        if not args.no_textures:
            built = build_textures(tmp)
            print(f"textures: {len(built)} files rendered")
        if not args.no_package:
            out = package(tmp)
            print(f"package: {out} ({out.stat().st_size} bytes)")
        if not args.no_validate:
            validate_only()


if __name__ == "__main__":
    main()
