#!/usr/bin/env python3
"""Build and validate the clean Agensi upload ZIP using only Python's stdlib."""

from __future__ import annotations

import argparse
import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILL_DIR = ROOT / "corporate-baddie-decision-analyst"
PACKAGE_FILES = (
    "SKILL.md",
    "scripts/analyze_csv.py",
    "examples/sample_sales.csv",
)
MAX_SCRIPT_BYTES = 20 * 1024
MAX_ZIP_BYTES = 50 * 1024 * 1024


def validate() -> list[Path]:
    paths = [SKILL_DIR / item for item in PACKAGE_FILES]
    missing = [str(path.relative_to(ROOT)) for path in paths if not path.is_file()]
    if missing:
        raise ValueError("Missing package files: " + ", ".join(missing))

    skill_text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
    if not skill_text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter")
    frontmatter = skill_text.split("---", 2)[1]
    for field in ("name:", "description:", "summary:", "version:", "tags:", "keywords:", "use_cases:"):
        if not re.search(rf"(?m)^{re.escape(field)}", frontmatter):
            raise ValueError(f"SKILL.md frontmatter is missing {field[:-1]}")

    script = SKILL_DIR / "scripts/analyze_csv.py"
    if script.stat().st_size > MAX_SCRIPT_BYTES:
        raise ValueError(f"{script.name} exceeds Agensi's 20 KB per-script guideline")

    for path in paths:
        if path.suffix.lower() not in {".md", ".py", ".csv"}:
            raise ValueError(f"Unsupported package file type: {path.name}")
        path.read_text(encoding="utf-8")
    return paths


def build(output: Path) -> tuple[int, list[str]]:
    paths = validate()
    output.parent.mkdir(parents=True, exist_ok=True)
    names = [path.relative_to(SKILL_DIR).as_posix() for path in paths]
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path, name in zip(paths, names):
            archive.write(path, arcname=name)

    if output.stat().st_size > MAX_ZIP_BYTES:
        output.unlink(missing_ok=True)
        raise ValueError("ZIP exceeds Agensi's 50 MB website upload limit")
    with zipfile.ZipFile(output) as archive:
        bad_member = archive.testzip()
        if bad_member:
            raise ValueError(f"ZIP integrity check failed at {bad_member}")
        if sorted(archive.namelist()) != sorted(names):
            raise ValueError("ZIP contents do not match the allowlist")
    return output.stat().st_size, names


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate and build the Agensi skill upload ZIP.")
    parser.add_argument("--output", type=Path, required=True, help="Output ZIP path")
    args = parser.parse_args()
    try:
        size, names = build(args.output)
    except (OSError, UnicodeError, ValueError, zipfile.BadZipFile) as error:
        print(f"Package validation failed: {error}", file=sys.stderr)
        return 2
    print(f"Package ready: {args.output} ({size} bytes)")
    for name in names:
        print(f"- {name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
