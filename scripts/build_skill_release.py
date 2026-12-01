#!/usr/bin/env python3
"""Build the deterministic, public Planly Skill release ZIP."""
from __future__ import annotations

import argparse
import hashlib
import io
from pathlib import Path
import re
import stat
import zipfile


SKILL_NAME = "planly-integrated-planning-assistant"
SKILL_DIR = Path(__file__).resolve().parents[1] / "skills" / SKILL_NAME
PUBLIC_FILES = (
    "SKILL.md",
    "VERSION",
    "agents/openai.yaml",
    "assets/icon.png",
    "assets/logo.png",
    "config/oauth-client.json",
    "config/system-endpoint.json",
    "references/job-follow-up.md",
    "references/parameter-building.md",
    "references/result-explanation.md",
    "references/scenario-analysis.md",
    "scripts/check_gateway_pat.py",
    "scripts/configure_codex_gateway_mcp.py",
)


def build_archive(skill_dir: Path) -> tuple[str, bytes]:
    files = {}
    for name in PUBLIC_FILES:
        path = skill_dir / name
        if path.is_symlink() or not path.resolve().is_relative_to(skill_dir.resolve()):
            raise ValueError(f"Invalid Skill source: {name}")
        files[name] = path.read_bytes()

    version = files["VERSION"].decode("utf-8").strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-[0-9A-Za-z.-]+)?", version):
        raise ValueError("Invalid Skill VERSION")
    lines = files["SKILL.md"].decode("utf-8").splitlines()
    if f"name: {SKILL_NAME}" not in lines or f'  version: "{version}"' not in lines:
        raise ValueError("SKILL.md must match the release name and VERSION")

    output = io.BytesIO()
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_STORED) as archive:
        for name in sorted(files):
            member = zipfile.ZipInfo(f"{SKILL_NAME}/{name}")
            member.create_system = 3
            member.external_attr = (stat.S_IFREG | 0o644) << 16
            archive.writestr(member, files[name])
    return version, output.getvalue()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--tag", help="Require a matching release tag")
    args = parser.parse_args()
    try:
        version, content = build_archive(SKILL_DIR)
        if args.tag and args.tag != f"v{version}":
            raise ValueError("Release tag must match Skill VERSION")
        args.output_dir.mkdir(parents=True, exist_ok=True)
        name = f"planly-skill-{version}.zip"
        (args.output_dir / name).write_bytes(content)
        digest = hashlib.sha256(content).hexdigest()
        (args.output_dir / f"{name}.sha256").write_text(f"{digest}  {name}\n", encoding="ascii")
        print(f"{digest}  {args.output_dir / name}")
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
