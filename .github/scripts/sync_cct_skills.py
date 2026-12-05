#!/usr/bin/env python3
"""
Sync skills from davila7/claude-code-templates (cli-tool/components/skills)
into Torve-Ai/skills (skills/<skill-name>/).

Design goals:
- Keep all skills in skills/<skill-name>/ on main so universal harnesses
  (`npx skills add Torve-Ai/skills ...`) work out of the box.
- Never overwrite NVIDIA skills. If a CCT skill name collides with an NVIDIA
  skill, prefix it with `cct-`.
- Handle internal CCT name collisions deterministically by disambiguating
  colliding entries as `<category>--<skill-name>` (or keeping the first sorted
  one if desired; disambiguating all colliding ones avoids ambiguity).
- Track CCT-managed skill directories in `.github/cct-manifest.json` so
  removed upstream CCT skills are pruned cleanly without touching NVIDIA skills.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

CCT_REPO_URL = "https://github.com/davila7/claude-code-templates.git"
MANIFEST_REL = Path(".github/cct-manifest.json")


def load_manifest(repo_root: Path) -> set[str]:
    manifest_path = repo_root / MANIFEST_REL
    if not manifest_path.is_file():
        return set()
    try:
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        return set(data.get("skills", []))
    except Exception:
        return set()


def save_manifest(repo_root: Path, skills: list[str], source_sha: str | None) -> None:
    manifest_path = repo_root / MANIFEST_REL
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": CCT_REPO_URL,
        "source_commit": source_sha,
        "count": len(skills),
        "skills": sorted(skills),
    }
    manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def discover_cct_skills(cct_skills_root: Path) -> list[tuple[str, str, Path]]:
    """
    Return sorted list of (category, raw_name, skill_dir) for every local skill
    directory containing SKILL.md under cli-tool/components/skills.
    """
    found: list[tuple[str, str, Path]] = []
    for skill_md in sorted(cct_skills_root.rglob("SKILL.md")):
        skill_dir = skill_md.parent
        rel = skill_dir.relative_to(cct_skills_root)
        parts = rel.parts
        if not parts:
            continue
        category = parts[0]
        raw_name = skill_dir.name
        found.append((category, raw_name, skill_dir))
    return found


def resolve_target_names(
    entries: list[tuple[str, str, Path]],
    nvidia_dirs: set[str],
) -> list[tuple[str, Path]]:
    counts = Counter(raw_name for _, raw_name, _ in entries)
    used: set[str] = set(nvidia_dirs)
    resolved: list[tuple[str, Path]] = []

    for category, raw_name, skill_dir in entries:
        if counts[raw_name] > 1:
            candidate = f"{category}-{raw_name}"
        else:
            candidate = raw_name

        if candidate in used:
            candidate = f"cct-{candidate}"

        # Final fallback if even cct-<name> collides
        if candidate in used:
            idx = 2
            while f"{candidate}-{idx}" in used:
                idx += 1
            candidate = f"{candidate}-{idx}"

        used.add(candidate)
        resolved.append((candidate, skill_dir))

    return resolved


def sync_skills(repo_root: Path, cct_repo: Path, source_sha: str | None) -> dict[str, int]:
    skills_root = repo_root / "skills"
    skills_root.mkdir(parents=True, exist_ok=True)

    cct_skills_root = cct_repo / "cli-tool" / "components" / "skills"
    if not cct_skills_root.is_dir():
        raise FileNotFoundError(f"Missing CCT skills directory: {cct_skills_root}")

    prev_managed = load_manifest(repo_root)
    existing_dirs = {d.name for d in skills_root.iterdir() if d.is_dir()}
    nvidia_dirs = existing_dirs - prev_managed

    entries = discover_cct_skills(cct_skills_root)
    targets = resolve_target_names(entries, nvidia_dirs)
    next_managed = {name for name, _ in targets}

    # Prune skills previously managed by CCT that are no longer in the resolved set
    removed = 0
    for old_name in sorted(prev_managed - next_managed):
        old_dir = skills_root / old_name
        if old_dir.is_dir():
            shutil.rmtree(old_dir)
            removed += 1

    # Copy/sync each CCT skill
    synced = 0
    for target_name, src_dir in targets:
        dest_dir = skills_root / target_name
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        shutil.copytree(src_dir, dest_dir)
        synced += 1

    save_manifest(repo_root, list(next_managed), source_sha)
    return {
        "discovered": len(entries),
        "synced": synced,
        "removed": removed,
        "nvidia_preserved": len(nvidia_dirs),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync skills from davila7/claude-code-templates")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Path to Torve-Ai/skills repository root",
    )
    parser.add_argument(
        "--cct-dir",
        type=Path,
        default=None,
        help="Optional path to an already-cloned claude-code-templates repo",
    )
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()

    if args.cct_dir:
        cct_repo = args.cct_dir.resolve()
        sha_proc = subprocess.run(
            ["git", "-C", str(cct_repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
        )
        source_sha = sha_proc.stdout.strip() if sha_proc.returncode == 0 else None
        stats = sync_skills(repo_root, cct_repo, source_sha)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            cct_repo = Path(tmp) / "claude-code-templates"
            subprocess.run(
                [
                    "git",
                    "clone",
                    "--depth",
                    "1",
                    "--filter=blob:none",
                    "--sparse",
                    CCT_REPO_URL,
                    str(cct_repo),
                ],
                check=True,
            )
            subprocess.run(
                ["git", "-C", str(cct_repo), "sparse-checkout", "set", "cli-tool/components/skills"],
                check=True,
            )
            sha_proc = subprocess.run(
                ["git", "-C", str(cct_repo), "rev-parse", "HEAD"],
                capture_output=True,
                text=True,
                check=True,
            )
            source_sha = sha_proc.stdout.strip()
            stats = sync_skills(repo_root, cct_repo, source_sha)

    print(
        f"CCT sync complete: discovered={stats['discovered']} "
        f"synced={stats['synced']} removed={stats['removed']} "
        f"nvidia_preserved={stats['nvidia_preserved']}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
