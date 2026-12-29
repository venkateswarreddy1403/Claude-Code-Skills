#!/usr/bin/env python3
"""Compare Spring configuration metadata across two resolved classpaths.

The input files contain JAR paths, one per line (recommended), or a conventional
platform-separated classpath. The report compares property metadata only; it
does not infer renames or prove runtime binding/behavior.
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import zipfile
from collections import defaultdict
from pathlib import Path
from typing import Any

METADATA_PATH = "META-INF/spring-configuration-metadata.json"
FIELDS = [
    "property", "status",
    "source_artifact", "source_version", "source_property_type",
    "source_source_type", "source_default", "source_deprecation",
    "target_artifact", "target_version", "target_property_type",
    "target_source_type", "target_default", "target_deprecation",
    "source_description", "target_description",
]


def read_classpath_file(path: Path) -> list[Path]:
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return []
    entries: list[str] = []
    for line in raw.splitlines():
        entries.extend(part for part in line.split(os.pathsep) if part)
    result: list[Path] = []
    seen: set[str] = set()
    for item in entries:
        p = Path(item.strip().strip('"')).expanduser()
        key = str(p.resolve()) if p.exists() else str(p)
        if key not in seen:
            seen.add(key)
            result.append(p)
    return result


def artifact_identity(jar: Path) -> tuple[str, str]:
    # Maven's artifact-version[-classifier].jar convention. This is inferred
    # provenance only; preserve the resolved dependency tree for exact GAVs.
    match = re.match(r"(?P<artifact>.+?)-(?P<version>\d[^/]*?)(?:-[^/]*)?\.jar$", jar.name)
    if match:
        return match.group("artifact"), match.group("version")
    return jar.name.removesuffix(".jar"), "UNKNOWN"


def load_metadata(classpath: list[Path], label: str) -> dict[str, list[dict[str, Any]]]:
    found: dict[str, list[dict[str, Any]]] = defaultdict(list)
    missing: list[str] = []
    for jar in classpath:
        if not jar.is_file():
            print(f"WARNING: {label}: classpath entry does not exist: {jar}", file=sys.stderr)
            continue
        if not zipfile.is_zipfile(jar):
            print(f"WARNING: {label}: classpath entry is not a readable JAR/ZIP: {jar}", file=sys.stderr)
            continue
        try:
            with zipfile.ZipFile(jar) as archive:
                try:
                    raw = archive.read(METADATA_PATH)
                except KeyError:
                    missing.append(str(jar))
                    continue
            payload = json.loads(raw.decode("utf-8"))
            if not isinstance(payload, dict) or not isinstance(payload.get("properties", []), list):
                raise ValueError("metadata must be an object with a properties array")
            artifact, version = artifact_identity(jar)
            for prop in payload.get("properties", []):
                if not isinstance(prop, dict):
                    print(f"WARNING: {label}: ignoring malformed property entry in {jar}", file=sys.stderr)
                    continue
                name = prop.get("name")
                if not isinstance(name, str) or not name:
                    continue
                found[name].append({
                    "artifact": artifact, "version": version,
                    "property_type": prop.get("type", ""),
                    "default": prop.get("defaultValue", ""),
                    "deprecation": prop.get("deprecation", ""),
                    "description": prop.get("description", ""),
                    "source_type": prop.get("sourceType", ""),
                })
        except (OSError, zipfile.BadZipFile, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
            print(f"WARNING: {label}: cannot read metadata from {jar}: {exc}", file=sys.stderr)
    if missing:
        print(
            f"INFO: {label}: {len(missing)} JAR(s) had no {METADATA_PATH}; "
            "absence is not proof that the artifact contributes no configuration.",
            file=sys.stderr,
        )
    return found


def canonical(value: Any) -> str:
    if value == "":
        return ""
    return json.dumps(value, sort_keys=True, ensure_ascii=False) if isinstance(value, (dict, list)) else str(value)


def flatten(items: list[dict[str, Any]]) -> dict[str, str]:
    keys = ("artifact", "version", "property_type", "default", "deprecation", "description", "source_type")
    # Retain all distinct contributors/values; never silently select one.
    return {key: " || ".join(sorted({canonical(item.get(key, "")) for item in items})) for key in keys}


def compare(source: dict[str, list[dict[str, Any]]], target: dict[str, list[dict[str, Any]]]) -> list[dict[str, str]]:
    rows: list[dict[str, str]] = []
    for name in sorted(set(source) | set(target)):
        src_items, tgt_items = source.get(name, []), target.get(name, [])
        src, tgt = flatten(src_items), flatten(tgt_items)
        if not src_items:
            status = "ADDED"
        elif not tgt_items:
            status = "REMOVED"
        else:
            changes = []
            if src["artifact"] != tgt["artifact"]:
                changes.append("CONTRIBUTING_ARTIFACT_CHANGED")
            if src["source_type"] != tgt["source_type"]:
                changes.append("SOURCE_TYPE_CHANGED")
            if src["property_type"] != tgt["property_type"]:
                changes.append("TYPE_CHANGED")
            if src["default"] != tgt["default"]:
                changes.append("DEFAULT_CHANGED")
            if src["deprecation"] != tgt["deprecation"]:
                changes.append("DEPRECATION_CHANGED")
            status = "+".join(changes) if changes else "UNCHANGED"
        rows.append({
            "property": name, "status": status,
            "source_artifact": src.get("artifact", ""),
            "source_version": src.get("version", ""),
            "source_property_type": src.get("property_type", ""),
            "source_source_type": src.get("source_type", ""),
            "source_default": src.get("default", ""),
            "source_deprecation": src.get("deprecation", ""),
            "target_artifact": tgt.get("artifact", ""),
            "target_version": tgt.get("version", ""),
            "target_property_type": tgt.get("property_type", ""),
            "target_source_type": tgt.get("source_type", ""),
            "target_default": tgt.get("default", ""),
            "target_deprecation": tgt.get("deprecation", ""),
            "source_description": src.get("description", ""),
            "target_description": tgt.get("description", ""),
        })
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source-classpath", required=True, type=Path)
    parser.add_argument("--target-classpath", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    source_cp = read_classpath_file(args.source_classpath)
    target_cp = read_classpath_file(args.target_classpath)
    if not source_cp or not target_cp:
        parser.error("both classpath files must contain at least one entry")
    source = load_metadata(source_cp, "source")
    target = load_metadata(target_cp, "target")
    rows = compare(source, target)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    counts: dict[str, int] = defaultdict(int)
    for row in rows:
        counts[row["status"]] += 1
    print(f"Source metadata properties: {len(source)}")
    print(f"Target metadata properties: {len(target)}")
    print(f"Compared property names: {len(rows)}")
    for status in sorted(counts):
        print(f"{status}: {counts[status]}")
    print(f"CSV report: {args.output}")
    print("Review duplicate contributors and missing metadata warnings before treating this as complete.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
