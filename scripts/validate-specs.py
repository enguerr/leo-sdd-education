#!/usr/bin/env python3
"""Valide les specs *.yaml.md et génère ages/index.json."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGES = ROOT / "ages"
FRONTMATTER_RE = re.compile(r"^---\s*\n(.*?)\n---", re.DOTALL)

REQUIRED_FIELDS = {
    "id",
    "version",
    "age_band",
    "domain",
    "objectives",
    "milestones",
    "activities",
    "french_context",
    "digital_ai",
    "ai_assistant",
    "red_flags",
    "sources",
    "routing",
}


def load_yaml_safe(content: str) -> dict:
    try:
        import yaml
    except ImportError:
        raise SystemExit("Install PyYAML: pip install pyyaml") from None
    return yaml.safe_load(content) or {}


def load_valid_bands() -> set[str]:
    data = load_yaml_safe((ROOT / "schema" / "age-bands.yaml").read_text(encoding="utf-8"))
    return {b["id"] for b in data.get("bands", [])}


def parse_spec(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    m = FRONTMATTER_RE.match(text)
    if not m:
        raise ValueError(f"No YAML frontmatter: {path}")
    return load_yaml_safe(m.group(1))


def validate_spec(path: Path, valid_bands: set[str], seen_ids: dict[str, str]) -> list[str]:
    errors: list[str] = []
    try:
        meta = parse_spec(path)
    except Exception as e:
        return [f"{path}: parse error — {e}"]

    missing = REQUIRED_FIELDS - set(meta.keys())
    if missing:
        errors.append(f"{path}: missing fields {missing}")

    spec_id = meta.get("id")
    if spec_id:
        if spec_id in seen_ids and seen_ids[spec_id] != str(path):
            # même id autorisé sur plusieurs âges si age_band différent
            pass
        seen_ids[f"{spec_id}@{meta.get('age_band')}"] = str(path)

    age_band = meta.get("age_band")
    if age_band and age_band not in valid_bands:
        errors.append(f"{path}: unknown age_band {age_band}")

    if meta.get("domain") == "sante":
        ai = meta.get("ai_assistant") or {}
        if not ai.get("must_escalate"):
            errors.append(f"{path}: sante spec requires ai_assistant.must_escalate")

    routing = meta.get("routing") or {}
    if not routing.get("primary_agent"):
        errors.append(f"{path}: routing.primary_agent required")

    sources = meta.get("sources") or []
    if not sources:
        errors.append(f"{path}: at least one source required")

    return errors


def build_index() -> dict:
    index: dict = {"child_birth_year": 2026, "bands": {}}
    for band_dir in sorted(AGES.iterdir()):
        if not band_dir.is_dir() or band_dir.name.startswith("."):
            continue
        specs = []
        for spec_file in sorted(band_dir.glob("*.yaml.md")):
            try:
                meta = parse_spec(spec_file)
                specs.append(
                    {
                        "id": meta.get("id"),
                        "version": meta.get("version"),
                        "domain": meta.get("domain"),
                        "priority": meta.get("priority"),
                        "path": str(spec_file.relative_to(ROOT)),
                        "primary_agent": (meta.get("routing") or {}).get("primary_agent"),
                    }
                )
            except Exception:
                continue
        if specs:
            index["bands"][band_dir.name] = {"specs": specs, "count": len(specs)}
    index["total_specs"] = sum(b["count"] for b in index["bands"].values())
    return index


def main() -> int:
    valid_bands = load_valid_bands()
    seen: dict[str, str] = {}
    all_errors: list[str] = []

    spec_files = list(AGES.glob("*/*.yaml.md"))
    if not spec_files:
        print("No spec files found.", file=sys.stderr)
        return 1

    for path in spec_files:
        all_errors.extend(validate_spec(path, valid_bands, seen))

    index = build_index()
    index_path = AGES / "index.json"
    index_path.write_text(json.dumps(index, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Index written: {index_path} ({index['total_specs']} specs)")

    if all_errors:
        for e in all_errors:
            print(e, file=sys.stderr)
        return 1

    print(f"OK — {len(spec_files)} spec files validated.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
