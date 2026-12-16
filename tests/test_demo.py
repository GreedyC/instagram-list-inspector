"""Installed-package and first-report checks using only invented observations."""

import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest import mock

from scripts.creator_report import analyze
from scripts import build_release, demo

ROOT = Path(__file__).resolve().parents[1]


class FirstReportTests(unittest.TestCase):
    def run_script(self, script, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(script), *map(str, args)],
            cwd=cwd,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_demo_has_both_formats_missing_data_and_partial_coverage(self):
        bundle = json.loads(
            (ROOT / "assets/demo-observations.json").read_text(encoding="utf-8")
        )
        model = analyze(bundle)
        self.assertEqual(len(model["posts"]), 3)
        self.assertEqual({row["format"] for row in model["posts"]}, {"post", "reel"})
        coffee = next(row for row in model["topics"] if row["topic"] == "Coffee")
        self.assertEqual((coffee["posts"], coffee["repeat_known_accounts"]), (2, 2))
        self.assertEqual(model["topic_overlap"][0]["known_count"], 1)
        reel = next(row for row in model["posts"] if row["format"] == "reel")
        self.assertIsNone(reel["commenters"])
        partial = next(
            row
            for row in model["posts"]
            if row["source_url"].endswith("SYNTHETIC_COFFEE_POST/")
        )
        self.assertEqual(
            (partial["likers"], partial["coverage"]), (5, "limited_evidence")
        )

    def test_demo_cli_works_outside_checkout_in_both_languages(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            for language in ("en", "tr"):
                with self.subTest(language=language):
                    output = root / f"{language} output ü"
                    result = self.run_script(
                        ROOT / "scripts/demo.py",
                        "--output-dir",
                        output,
                        "--language",
                        language,
                        cwd=root,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    html = (output / "demo.html").read_text(encoding="utf-8")
                    model = json.loads(
                        (output / "demo.json").read_text(encoding="utf-8")
                    )
                    self.assertEqual(model["identity_mode"], "aggregate")
                    self.assertEqual(len(model["posts"]), 3)
                    self.assertIn(f'<html lang="{language}">', html)
                    self.assertNotIn("__REPORT_DATA__", html)
                    self.assertNotIn("90000000001", json.dumps(model))
                    self.assertTrue(all(not row["accounts"] for row in model["posts"]))

    def test_cli_paths_work_in_a_legacy_ascii_console(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder) / "İstanbul output"
            for script, args, expected in (
                (
                    "demo.py",
                    ["--output-dir", str(root / "demo")],
                    root / "demo/demo.html",
                ),
                (
                    "build_release.py",
                    ["--output", str(root / "skill.zip")],
                    root / "skill.zip",
                ),
            ):
                with self.subTest(script=script):
                    result = subprocess.run(
                        [sys.executable, str(ROOT / "scripts" / script), *args],
                        text=True,
                        capture_output=True,
                        check=False,
                        env={**os.environ, "PYTHONIOENCODING": "ascii"},
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertTrue(expected.is_file())
                    self.assertIn(expected.resolve().as_uri(), result.stdout)

    def test_demo_refuses_either_existing_output_before_writing(self):
        with tempfile.TemporaryDirectory() as folder:
            for name in ("demo.html", "demo.json"):
                with self.subTest(name=name):
                    output = Path(folder) / name.replace(".", "-")
                    output.mkdir()
                    existing = output / name
                    existing.write_bytes(b"keep this report")
                    result = self.run_script(
                        ROOT / "scripts/demo.py", "--output-dir", output
                    )
                    self.assertEqual(result.returncode, 2)
                    self.assertEqual(existing.read_bytes(), b"keep this report")
                    self.assertEqual(list(output.iterdir()), [existing])

    def test_open_uses_a_local_file_and_preserves_output_if_browser_unavailable(self):
        with tempfile.TemporaryDirectory() as folder:
            with mock.patch.object(
                demo.webbrowser, "open", return_value=False
            ) as opened:
                with contextlib.redirect_stdout(io.StringIO()):
                    status = demo.main(["--output-dir", folder, "--open"])
            self.assertEqual(status, 0)
            opened.assert_called_once_with(
                (Path(folder) / "demo.html").resolve().as_uri()
            )
            self.assertTrue((Path(folder) / "demo.json").is_file())

    def test_release_archive_runs_in_both_client_install_layouts(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            archive = root / "skill.zip"
            result = self.run_script(
                ROOT / "scripts/build_release.py", "--output", archive, cwd=root
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            with zipfile.ZipFile(archive) as package:
                names = package.namelist()
                self.assertTrue(
                    all(name.startswith("instagram-list-inspector/") for name in names)
                )
                self.assertFalse(
                    any(
                        "tests/" in name or "__pycache__" in name or ".git/" in name
                        for name in names
                    )
                )
                for client in (".agents", ".claude"):
                    with self.subTest(client=client):
                        skills = root / client / "skills"
                        package.extractall(skills)
                        installed = skills / "instagram-list-inspector"
                        self.assertTrue((installed / "SKILL.md").is_file())
                        result = self.run_script(
                            installed / "scripts/demo.py",
                            "--output-dir",
                            root / f"{client}-report",
                            cwd=root,
                        )
                        self.assertEqual(result.returncode, 0, result.stderr)
                        model = json.loads(
                            (root / f"{client}-report/demo.json").read_text(
                                encoding="utf-8"
                            )
                        )
                        self.assertEqual(len(model["posts"]), 3)

    def test_release_builder_rejects_symlinked_parent_directories(self):
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder).resolve()
            checkout = root / "checkout"
            checkout.mkdir()
            outside = root / "private"
            outside.mkdir()
            (outside / "fixture.json").write_text("private sentinel", encoding="utf-8")
            internal = checkout / "real-assets"
            internal.mkdir()
            (internal / "fixture.json").write_text("public fixture", encoding="utf-8")
            for target in (outside, internal):
                with self.subTest(target=target):
                    assets = checkout / "assets"
                    try:
                        assets.symlink_to(target, target_is_directory=True)
                    except OSError as exc:
                        self.skipTest(f"Directory symlinks are unavailable: {exc}")
                    output = root / f"{target.name}.zip"
                    try:
                        with (
                            mock.patch.object(build_release, "ROOT", checkout),
                            mock.patch.object(build_release, "FILES", ("assets/fixture.json",)),
                            self.assertRaisesRegex(ValueError, "symlinked"),
                        ):
                            build_release.build_archive(output)
                        self.assertFalse(output.exists())
                    finally:
                        assets.unlink()

    def test_release_builder_refuses_to_replace_an_archive(self):
        with tempfile.TemporaryDirectory() as folder:
            archive = Path(folder) / "skill.zip"
            archive.write_bytes(b"keep this archive")
            result = self.run_script(
                ROOT / "scripts/build_release.py", "--output", archive
            )
            self.assertEqual(result.returncode, 2)
            self.assertEqual(archive.read_bytes(), b"keep this archive")


if __name__ == "__main__":
    unittest.main()
