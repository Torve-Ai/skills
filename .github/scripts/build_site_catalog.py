"""Publish a fallback website inventory from installed skill files."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[2]
metadata = root / ".github"
nvidia = set(json.loads((metadata / "nvidia-manifest.json").read_text(encoding="utf-8"))["skills"])
slugs = sorted(
    skill.parent.name
    for skill in (root / "skills").glob("*/SKILL.md")
    if skill.is_file() and re.fullmatch(r"[A-Za-z0-9._-]+", skill.parent.name)
)
if not slugs:
    raise SystemExit("No skills found. The published catalog was left unchanged.")

catalog = {
    "count": len(slugs),
    "nvidia": [slug for slug in slugs if slug in nvidia],
    "community": [slug for slug in slugs if slug not in nvidia],
}
(metadata / "site-catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="utf-8")

print(f"Catalog has {len(slugs):,} skills")
