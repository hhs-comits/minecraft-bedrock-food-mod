#!/usr/bin/env python3
"""Validate the Bedrock Add-On and package it as a ready-to-import .mcaddon file."""

from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BP_DIR = ROOT / "packs" / "BP"
RP_DIR = ROOT / "packs" / "RP"
DIST_DIR = ROOT / "dist"
OUTPUT_FILE = DIST_DIR / "minecraft-bedrock-food-mod.mcaddon"


def load_json(path: Path) -> dict | list:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        raise ValueError(f"Invalid JSON in {path.relative_to(ROOT)}: {exc}") from exc


def validate_packs() -> list[str]:
    errors: list[str] = []

    # 1. Validate all JSON files parse cleanly
    for pack_dir in (BP_DIR, RP_DIR):
        for json_file in sorted(pack_dir.rglob("*.json")):
            try:
                load_json(json_file)
            except ValueError as exc:
                errors.append(str(exc))

    if errors:
        return errors

    # 2. Validate manifests & UUID cross-references
    bp_manifest = load_json(BP_DIR / "manifest.json")
    rp_manifest = load_json(RP_DIR / "manifest.json")

    bp_uuid = bp_manifest["header"]["uuid"]
    rp_uuid = rp_manifest["header"]["uuid"]
    all_uuids = [
        bp_uuid,
        rp_uuid,
        *(m["uuid"] for m in bp_manifest.get("modules", [])),
        *(m["uuid"] for m in rp_manifest.get("modules", [])),
    ]
    if len(set(all_uuids)) != len(all_uuids):
        errors.append("Duplicate UUID detected across BP/RP manifests.")

    bp_deps = {d["uuid"] for d in bp_manifest.get("dependencies", [])}
    rp_deps = {d["uuid"] for d in rp_manifest.get("dependencies", [])}
    if rp_uuid not in bp_deps:
        errors.append("BP manifest does not depend on RP header UUID.")
    if bp_uuid not in rp_deps:
        errors.append("RP manifest does not depend on BP header UUID.")

    for pack_dir in (BP_DIR, RP_DIR):
        if not (pack_dir / "pack_icon.png").exists():
            errors.append(f"Missing pack_icon.png in {pack_dir.relative_to(ROOT)}")

    # 3. Collect RP geometries, textures, and lang keys
    geometries: set[str] = set()
    for geo_file in (RP_DIR / "models").rglob("*.geo.json"):
        geo_data = load_json(geo_file)
        for geo in geo_data.get("minecraft:geometry", []):
            geo_id = geo["description"]["identifier"]
            geometries.add(geo_id)
            # Check Bedrock 30x30x30 custom block geometry bounds
            min_x = min_y = min_z = float("inf")
            max_x = max_y = max_z = float("-inf")
            for bone in geo.get("bones", []):
                for cube in bone.get("cubes", []):
                    ox, oy, oz = cube["origin"]
                    sx, sy, sz = cube["size"]
                    min_x, max_x = min(min_x, ox), max(max_x, ox + sx)
                    min_y, max_y = min(min_y, oy), max(max_y, oy + sy)
                    min_z, max_z = min(min_z, oz), max(max_z, oz + sz)
            if (max_x - min_x) > 30 or (max_y - min_y) > 30 or (max_z - min_z) > 30:
                errors.append(
                    f"Geometry {geo_id} exceeds Bedrock 30x30x30 block bounds: "
                    f"{max_x - min_x}x{max_y - min_y}x{max_z - min_z}"
                )

    terrain_tex = load_json(RP_DIR / "textures" / "terrain_texture.json")["texture_data"]
    item_tex = load_json(RP_DIR / "textures" / "item_texture.json")["texture_data"]

    for tex_key, entry in terrain_tex.items():
        tex_path = RP_DIR / f"{entry['textures']}.png"
        if not tex_path.exists():
            errors.append(f"Missing terrain texture for '{tex_key}': {tex_path.relative_to(ROOT)}")

    for tex_key, entry in item_tex.items():
        tex_path = RP_DIR / f"{entry['textures']}.png"
        if not tex_path.exists():
            errors.append(f"Missing item texture for '{tex_key}': {tex_path.relative_to(ROOT)}")

    lang_lines = (RP_DIR / "texts" / "en_US.lang").read_text(encoding="utf-8").splitlines()
    lang_keys = {line.split("=", 1)[0].strip() for line in lang_lines if "=" in line}

    # 4. Validate blocks reference existing geometry, textures, and lang keys
    for block_file in sorted((BP_DIR / "blocks").glob("*.json")):
        block = load_json(block_file)["minecraft:block"]
        comps = block["components"]
        geo_ref = comps.get("minecraft:geometry")
        geo_id = geo_ref["identifier"] if isinstance(geo_ref, dict) else geo_ref
        if geo_id and not geo_id.startswith("minecraft:") and geo_id not in geometries:
            errors.append(f"Block {block_file.name} references unknown geometry '{geo_id}'")
        for mat in comps.get("minecraft:material_instances", {}).values():
            if isinstance(mat, dict) and "texture" in mat:
                if mat["texture"] not in terrain_tex:
                    errors.append(f"Block {block_file.name} references unknown terrain texture '{mat['texture']}'")
        display_name = comps.get("minecraft:display_name")
        if display_name and display_name not in lang_keys:
            errors.append(f"Block {block_file.name} missing en_US.lang key '{display_name}'")

    # 5. Validate items reference existing textures and lang keys
    for item_file in sorted((BP_DIR / "items").glob("*.json")):
        item = load_json(item_file)["minecraft:item"]
        comps = item["components"]
        icon = comps.get("minecraft:icon")
        tex_key = icon["textures"]["default"] if isinstance(icon, dict) else icon
        if tex_key not in item_tex:
            errors.append(f"Item {item_file.name} references unknown item texture '{tex_key}'")
        display_name = comps.get("minecraft:display_name", {}).get("value")
        if display_name and display_name not in lang_keys:
            errors.append(f"Item {item_file.name} missing en_US.lang key '{display_name}'")
        if "minecraft:food" in comps and "minecraft:use_modifiers" not in comps:
            errors.append(f"Food item {item_file.name} must include minecraft:use_modifiers")

    return errors


def build_mcaddon() -> Path:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(OUTPUT_FILE, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for folder_name, pack_dir in (("foodmod_BP", BP_DIR), ("foodmod_RP", RP_DIR)):
            for file_path in sorted(pack_dir.rglob("*")):
                if file_path.is_file():
                    arcname = f"{folder_name}/{file_path.relative_to(pack_dir).as_posix()}"
                    zf.write(file_path, arcname)
    return OUTPUT_FILE


def main() -> int:
    errors = validate_packs()
    if errors:
        print("Validation failed:", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    output = build_mcaddon()
    print(f"Validation passed! Built {output.relative_to(ROOT)} ({output.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
