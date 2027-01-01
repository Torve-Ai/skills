"""Publish the website inventory and README total from installed skill files."""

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

readme = root / "README.md"
original = readme.read_bytes()
line = f"<!-- torve-catalog-count --> **{len(slugs):,} skills in the catalog.** <!-- /torve-catalog-count -->".encode()
pattern = rb"<!-- torve-catalog-count -->[^\r\n]*<!-- /torve-catalog-count -->"
updated, replacements = re.subn(pattern, line, original, count=1)
if replacements != 1:
    raise SystemExit("Missing catalog count marker in README.md")
readme.write_bytes(updated)
print(f"Catalog has {len(slugs):,} skills")
