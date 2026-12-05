#!/usr/bin/env python3
"""
Sync skills from NVIDIA/skills (skills/) into Torve-Ai/skills (skills/).

Avoids `git merge upstream/main` so:
- `.github/workflows/*` is never modified by upstream (which GITHUB_TOKEN cannot push).
- Customizations in `README.md`, `docs/`, and `plugins/` never cause merge conflicts.
- CCT-managed skills (listed in `.github/cct-manifest.json`) are never touched.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

NVIDIA_REPO_URL = "https://github.com/NVIDIA/skills.git"
CCT_MANIFEST_REL = Path(".github/cct-manifest.json")
NVIDIA_MANIFEST_REL = Path(".github/nvidia-manifest.json")


def load_json_skills(path: Path) -> set[str]:
    if not path.is_file():
        return set()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        return set(data.get("skills", []))
    except Exception:
        return set()


def save_nvidia_manifest(repo_root: Path, skills: list[str], source_sha: str | None) -> None:
    manifest_path = repo_root / NVIDIA_MANIFEST_REL
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "source": NVIDIA_REPO_URL,
        "source_commit": source_sha,
        "count": len(skills),
        "skills": sorted(skills),
    }
    manifest_path.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def sync_nvidia(repo_root: Path, nvidia_repo: Path, source_sha: str | None) -> dict[str, int]:
    skills_root = repo_root / "skills"
    skills_root.mkdir(parents=True, exist_ok=True)

    src_skills_root = nvidia_repo / "skills"
    if not src_skills_root.is_dir():
        raise FileNotFoundError(f"Missing NVIDIA skills directory: {src_skills_root}")

    cct_managed = load_json_skills(repo_root / CCT_MANIFEST_REL)
    prev_nvidia = load_json_skills(repo_root / NVIDIA_MANIFEST_REL)

    upstream_dirs = sorted(d for d in src_skills_root.iterdir() if d.is_dir())
    next_nvidia: set[str] = set()

    synced = 0
    for src_dir in upstream_dirs:
        name = src_dir.name
        if name in cct_managed:
            # Should not happen (0 collisions), but never clobber CCT-managed dir silently.
            continue
        dest_dir = skills_root / name
        if dest_dir.exists():
            shutil.rmtree(dest_dir)
        shutil.copytree(src_dir, dest_dir)
        next_nvidia.add(name)
        synced += 1

    removed = 0
    for old_name in sorted(prev_nvidia - next_nvidia):
        if old_name in cct_managed:
            continue
        old_dir = skills_root / old_name
        if old_dir.is_dir():
            shutil.rmtree(old_dir)
            removed += 1

    save_nvidia_manifest(repo_root, list(next_nvidia), source_sha)
    return {
        "synced": synced,
        "removed": removed,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync skills from NVIDIA/skills")
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parents[2],
        help="Path to Torve-Ai/skills repository root",
    )
    args = parser.parse_args()
    repo_root = args.repo_root.resolve()

    with tempfile.TemporaryDirectory() as tmp:
        nvidia_repo = Path(tmp) / "nvidia-skills"
        subprocess.run(
            [
                "git",
                "clone",
                "--depth",
                "1",
                "--filter=blob:none",
                "--sparse",
                NVIDIA_REPO_URL,
                str(nvidia_repo),
            ],
            check=True,
        )
        subprocess.run(
            ["git", "-C", str(nvidia_repo), "sparse-checkout", "set", "skills"],
            check=True,
        )
        sha_proc = subprocess.run(
            ["git", "-C", str(nvidia_repo), "rev-parse", "HEAD"],
            capture_output=True,
            text=True,
            check=True,
        )
        source_sha = sha_proc.stdout.strip()
        stats = sync_nvidia(repo_root, nvidia_repo, source_sha)

    print(f"NVIDIA sync complete: synced={stats['synced']} removed={stats['removed']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
