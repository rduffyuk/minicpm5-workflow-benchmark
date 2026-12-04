#!/usr/bin/env python3
"""Offline integrity and count verifier for the VW-2437 benchmark package."""

from __future__ import annotations

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def main() -> int:
    manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
    for rel_path, expected_sha in manifest["files"].items():
        target = ROOT / rel_path
        if not target.is_file():
            print(f"MISSING: {rel_path}", file=sys.stderr)
            return 1
        actual_sha = hashlib.sha256(target.read_bytes()).hexdigest()
        if actual_sha != expected_sha:
            print(f"HASH MISMATCH: {rel_path}: {actual_sha} != {expected_sha}", file=sys.stderr)
            return 1

    summary = json.loads((ROOT / "results/verdict-summary.json").read_text(encoding="utf-8"))
    groups = summary["groups"]
    total_episodes = sum(g["total"] for g in groups)
    if len(groups) != 14 or total_episodes != 42:
        print(f"UNEXPECTED COUNTS: groups={len(groups)}, episodes={total_episodes}", file=sys.stderr)
        return 1

    posthoc = json.loads((ROOT / "results/posthoc-results.json").read_text(encoding="utf-8"))
    if not posthoc["reference"]["pass"] or len(posthoc["results"]) != 6:
        print("UNEXPECTED POSTHOC STRUCTURE", file=sys.stderr)
        return 1

    print(f"OK: verified {len(manifest['files'])} files, {len(groups)} groups, {total_episodes} episodes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
