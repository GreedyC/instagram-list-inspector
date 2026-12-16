"""Build the installable skill ZIP from an explicit list of public files."""

from __future__ import annotations

import argparse
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME = "instagram-list-inspector"
FILES = (
    "SKILL.md",
    "README.md",
    "QUICKSTART.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    "LICENSE",
    "agents/openai.yaml",
    "assets/creator-report.html",
    "assets/demo-observations.json",
    "references/analysis-playbook.md",
    "references/creator-analysis.md",
    "references/first-report.md",
    "scripts/creator_report.py",
    "scripts/demo.py",
    "scripts/build_release.py",
)


def build_archive(output):
    root = ROOT.resolve()
    sources = [root / name for name in sorted(FILES)]
    for path in sources:
        if not path.is_file() or path.resolve() != path:
            raise ValueError(
                f"Missing or symlinked release file: {path.relative_to(root)}"
            )
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    # x avoids replacing an existing release. Fixed metadata avoids local timestamps
    # and permissions; no working-tree discovery includes private files.
    with zipfile.ZipFile(output, "x", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sources:
            info = zipfile.ZipInfo(
                f"{NAME}/{path.relative_to(root).as_posix()}", (1980, 1, 1, 0, 0, 0)
            )
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    return output


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        print(build_archive(args.output).resolve().as_uri())
    except (OSError, ValueError) as exc:
        print(f"Release could not be built: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
