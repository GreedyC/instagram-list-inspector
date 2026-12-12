"""Create an offline synthetic report; never connect to Instagram."""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import webbrowser
from pathlib import Path

if __package__:
    from .creator_report import InputError, analyze, render_report, require, write_new
else:
    from creator_report import InputError, analyze, render_report, require, write_new

ROOT = Path(__file__).resolve().parents[1]


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--output-dir",
        type=Path,
        help="new report directory (default: a fresh temporary directory)",
    )
    parser.add_argument("--language", choices=["en", "tr"], default="en")
    parser.add_argument(
        "--open",
        action="store_true",
        help="open the local HTML in your default browser",
    )
    args = parser.parse_args(argv)
    try:
        bundle = json.loads(
            (ROOT / "assets/demo-observations.json").read_text(encoding="utf-8")
        )
        if args.language == "tr":
            bundle["title"] = "Sentetik demo · Kahve gönderileri ve Reels"
            bundle["question"] = (
                "Bütün gönderi ve hesaplar uydurmadır; Instagram girişi veya veri toplama yoktur. "
                "Gözlenen Coffee ve Coding katılımcılarını karşılaştır. Konu filtresini, aramayı ve satır içi kanıtları dene."
            )
        model = analyze(bundle, identity_mode="aggregate")
        output = (
            (
                args.output_dir
                or Path(tempfile.mkdtemp(prefix="instagram-list-inspector-demo-"))
            )
            .expanduser()
            .resolve()
        )
        report = output / "demo.html"
        exported = output / "demo.json"
        require(
            not report.exists() and not exported.exists(),
            "demo output already exists; choose a new directory",
        )
        write_new(report, render_report(model, args.language))
        write_new(exported, json.dumps(model, ensure_ascii=False, indent=2) + "\n")
    except (InputError, OSError, json.JSONDecodeError) as exc:
        print(f"Demo could not be created: {exc}", file=sys.stderr)
        return 2
    print("Synthetic demo ready (no Instagram access).")
    print(
        f"{len(model['posts'])} posts/Reels, {len(model['topics'])} topics; aggregate report."
    )
    print(f"HTML: {report.as_uri()}")
    print(f"JSON: {exported.as_uri()}")
    if args.open and not webbrowser.open(report.as_uri()):
        print("Browser did not open automatically. Open the HTML link above.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
