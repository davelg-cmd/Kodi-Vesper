#!/usr/bin/env python3
"""Build a static Kodi add-on repository from the validated VESPER skin ZIP."""
from __future__ import annotations

import argparse
import hashlib
import shutil
import tempfile
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPOSITORY_ADDON = ROOT / "repository.vesper" / "addon.xml"
REPOSITORY_CHANGELOG = ROOT / "repository.vesper" / "changelog.txt"
BASE_URL = "https://raw.githubusercontent.com/davelg-cmd/Kodi-Vesper/task/vesper-3.0/repository/"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--skin-zip", required=True, type=Path)
    parser.add_argument("--out", default=ROOT / "repository", type=Path)
    args = parser.parse_args()

    if not args.skin_zip.is_file():
        raise SystemExit(f"Skin ZIP not found: {args.skin_zip}")
    if not REPOSITORY_ADDON.is_file():
        raise SystemExit(f"Repository add-on manifest not found: {REPOSITORY_ADDON}")

    args.out.mkdir(parents=True, exist_ok=True)
    skin_zip_name = args.skin_zip.name
    if not skin_zip_name.startswith("skin.vesper-") or not skin_zip_name.endswith(".zip"):
        raise SystemExit(f"Unexpected skin package name: {skin_zip_name}")

    with tempfile.TemporaryDirectory(prefix="vesper-repo-") as temp_dir:
        temp = Path(temp_dir)
        with zipfile.ZipFile(args.skin_zip) as archive:
            bad = archive.testzip()
            if bad:
                raise SystemExit(f"Corrupt skin ZIP entry: {bad}")
            archive.extractall(temp)

        skin_dir = temp / "skin.vesper"
        skin_manifest = skin_dir / "addon.xml"
        skin_icon = skin_dir / "resources" / "icon.png"
        if not skin_manifest.is_file() or not skin_icon.is_file():
            raise SystemExit("Skin package is missing addon.xml or resources/icon.png")

        skin_root = ET.parse(skin_manifest).getroot()
        if skin_root.get("id") != "skin.vesper":
            raise SystemExit("Skin package has an unexpected add-on id")
        skin_version = skin_root.get("version", "")
        if skin_zip_name != f"skin.vesper-{skin_version}.zip":
            raise SystemExit("Skin ZIP filename does not match addon.xml version")

        repo_root = ET.parse(REPOSITORY_ADDON).getroot()
        if repo_root.get("id") != "repository.vesper":
            raise SystemExit("Repository add-on manifest has an unexpected id")

        addons = ET.Element("addons")
        addons.append(repo_root)
        addons.append(skin_root)
        ET.indent(addons, space="  ")
        addons_path = args.out / "addons.xml"
        ET.ElementTree(addons).write(addons_path, encoding="UTF-8", xml_declaration=True)

        digest = hashlib.md5(addons_path.read_bytes()).hexdigest()
        (args.out / "addons.xml.md5").write_text(digest + "\n", encoding="ascii")

        shutil.copy2(args.skin_zip, args.out / skin_zip_name)

        repo_version = repo_root.get("version", "1.0.0")
        repo_zip_path = args.out / f"repository.vesper-{repo_version}.zip"
        with zipfile.ZipFile(repo_zip_path, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as package:
            package.write(REPOSITORY_ADDON, "repository.vesper/addon.xml")
            if REPOSITORY_CHANGELOG.is_file():
                package.write(REPOSITORY_CHANGELOG, "repository.vesper/changelog.txt")
            package.write(skin_icon, "repository.vesper/resources/icon.png")
            fanart = skin_dir / "resources" / "fanart.jpg"
            if fanart.is_file():
                package.write(fanart, "repository.vesper/resources/fanart.jpg")

        with zipfile.ZipFile(repo_zip_path) as package:
            bad = package.testzip()
            if bad:
                raise SystemExit(f"Corrupt repository ZIP entry: {bad}")
            if not any(n == "repository.vesper/addon.xml" for n in package.namelist()):
                raise SystemExit("Repository ZIP does not contain its add-on manifest")

    print(f"Published repository index for skin.vesper {skin_version}")
    print(f"Repository directory: {args.out}")
    for path in sorted(args.out.iterdir()):
        if path.is_file():
            print(f"  {path.name}: {path.stat().st_size} bytes")


if __name__ == "__main__":
    main()
