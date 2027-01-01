#!/usr/bin/env python3
"""Tests for check_kit.py (stdlib unittest, no network).

Run: python3 -m unittest discover -s tools -p 'test_*.py'
"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CHECKER = HERE / "check_kit.py"
REQUIRED = [
    "README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "ROADMAP.md", "CHANGELOG.md", "SECURITY.md", "SUPPORT.md",
    "templates/research-dossier.md", "templates/source-tracker.md",
    "templates/slide-outline.md", "checklists/delivery-checklist.md",
]


def run(root):
    return subprocess.run([sys.executable, str(CHECKER), str(root)],
                          capture_output=True, text=True)


MIT_TEXT = """MIT License

Copyright (c) 2026 Example

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software, to use, copy, modify, merge, publish, distribute,
sublicense, and/or sell copies of the Software.

The above copyright notice and this permission notice shall be included in
all copies.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND. IN NO EVENT
SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM.
"""


INDEX = ("\n`templates/research-dossier.md` `templates/source-tracker.md` "
         "`templates/slide-outline.md` `checklists/delivery-checklist.md` "
         "[example](examples/ok.md)\n")


def make_kit(root, readme="# Kit\n"):
    readme = readme + INDEX
    for rel in REQUIRED:
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        content = readme if rel == "README.md" else MIT_TEXT if rel == "LICENSE" else "# x\n"
        path.write_text(content, encoding="utf-8")
    (root / "examples").mkdir(exist_ok=True)
    (root / "examples" / "ok.md").write_text(
        "# Example\n\nCONFIRMED fact. ESTIMATE guess. NOT DECLARED gap.\n",
        encoding="utf-8")


class CheckKitTests(unittest.TestCase):
    def test_real_kit_passes(self):
        result = run(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_broken_link_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root, "# Kit\n[missing](nope.md)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("broken link", result.stdout)

    def test_unlabelled_example_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "examples" / "ok.md").write_text("no labels here\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("without claim labels", result.stdout)

    def test_example_missing_one_label_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "examples" / "ok.md").write_text(
                "CONFIRMED fact. ESTIMATE guess.\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing claim labels NOT DECLARED", result.stdout)

    def test_placeholder_marker_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root, "# Kit\nTODO: finish this\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("placeholder marker", result.stdout)

    def test_missing_required_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root); (root / "LICENSE").unlink()
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing required file: LICENSE", result.stdout)

    def test_truncated_license_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "LICENSE").write_text(
                "MIT License\n\nPermission is hereby granted, free of charge.\n",
                encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("not the standard MIT text", result.stdout)

    def test_link_inside_code_fence_is_ignored(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n\n```markdown\n[example](nope.md)\n```\n")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_broken_anchor_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n\n## Real Section\n\n[go](#no-such-section)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("broken anchor", result.stdout)

    def test_valid_anchors_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n\n## What's Inside?\n\n"
                           "[a](#whats-inside) [b](LICENSE#x) [c](other.md#part-two)\n")
            (root / "other.md").write_text("# Other\n\n## Part Two\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_angle_bracket_and_encoded_space_links_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[a](<my file.md>) [b](my%20file.md)\n")
            (root / "my file.md").write_text("# x\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_broken_reference_definition_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go][missing]\n\n[missing]: nope.md\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("broken link", result.stdout)

    def test_undefined_reference_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go][nowhere] and [also][]\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("undefined link reference [nowhere]", result.stdout)
            self.assertIn("undefined link reference [also]", result.stdout)

    def test_valid_reference_links_resolve(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go][Other] [other][] [site][web]\n\n"
                           "[other]: other.md#part-two\n"
                           "[web]: https://example.com\n")
            (root / "other.md").write_text("# Other\n\n## Part Two\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


    def test_orphan_template_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "templates" / "hidden.md").write_text("# x\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("not linked from README.md: templates/hidden.md",
                          result.stdout)

    def test_document_without_title_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "untitled.md").write_text(
                "Body text with no heading.\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("no top-level heading (# Title) in docs/untitled.md",
                          result.stdout)

    def test_github_template_without_title_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / ".github").mkdir()
            (root / ".github" / "pull_request_template.md").write_text(
                "## What changed\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


    def test_two_titles_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "two-titles.md").write_text(
                "# First\n\n# Second\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("more than one top-level heading", result.stdout)

    def test_skipped_heading_level_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "skipped.md").write_text(
                "# Title\n\n### Too deep\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("skipped heading level", result.stdout)

    def test_nested_headings_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "nested.md").write_text(
                "# Title\n\n## Section\n\n### Detail\n\n## Next\n",
                encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_link_without_text_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[](other.md)\n")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("link without text", result.stdout)

    def test_image_without_alt_text_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n![](https://example.com/x.png) "
                           "![diagram](https://example.com/y.png)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("image without alt text", result.stdout)
            self.assertNotIn("y.png", result.stdout)

    def test_table_row_with_wrong_cell_count_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "table.md").write_text(
                "# T\n\n| A | B |\n|---|---|\n| only one |\n",
                encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("table row has 1 cells, header has 2", result.stdout)

    def test_table_separator_mismatch_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "table.md").write_text(
                "# T\n\n| A | B |\n|---|\n| 1 | 2 |\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("table separator has 1 cells", result.stdout)

    def test_table_with_code_and_escaped_pipes_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp); make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "table.md").write_text(
                "# T\n\n| A | B |\n|---|---|\n| `x|y` | a \\| b |\n",
                encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_reference_definition_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go][Other]\n\n"
                           "[other]: other.md\n[OTHER]: other.md\n")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("duplicate link reference definition [OTHER]",
                          result.stdout)


    def test_unused_reference_definition_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go][other]\n\n"
                           "[other]: other.md\n[stale]: other.md\n")
            (root / "other.md").write_text("# Other\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("unused link reference definition [stale]",
                          result.stdout)
            self.assertNotIn("[other]", result.stdout)


    def test_valid_footnotes_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n\nClaim.[^src] Other.[^note]\n\n"
                           "[^src]: Official source.\n"
                           "[^note]: Checked by hand.\n")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_unmatched_footnotes_fail(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n\nClaim.[^missing] Cited.[^dup]\n\n"
                           "[^dup]: First note.\n"
                           "[^dup]: Second note.\n"
                           "[^orphan]: Never cited.\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("undefined footnote [^missing]", result.stdout)
            self.assertIn("duplicate footnote definition [^dup]", result.stdout)
            self.assertIn("unused footnote definition [^orphan]", result.stdout)

    def test_empty_link_target_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[go]() [top](#) [ok](#kit)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout.count("empty link target"), 2)

    def test_link_escaping_repository_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "kit"
            root.mkdir()
            make_kit(root, "# Kit\n[out](../outside.md)\n")
            (Path(tmp) / "outside.md").write_text("# Outside\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("link escapes repository root", result.stdout)

    def test_absolute_path_link_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[guide](/docs/guide.md)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("absolute-path link", result.stdout)

    def test_parent_link_inside_repository_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root)
            (root / "docs").mkdir()
            (root / "docs" / "guide.md").write_text(
                "# Guide\n[home](../README.md)\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_non_utf8_file_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root)
            # "citt\xe0" in Windows-1252: renders as a replacement
            # character on GitHub instead of the accented letter.
            (root / "docs-note.md").write_bytes(b"# Note\n\ncitt\xe0\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("not valid UTF-8: docs-note.md", result.stdout)

    def test_utf8_accented_file_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root)
            (root / "docs-note.md").write_text(
                "# Note\n\ncitt\u00e0, perch\u00e9, gi\u00e0\n", encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_insecure_http_link_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[source](http://example.com/page)\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("insecure http link", result.stdout)

    def test_https_and_localhost_links_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n[source](https://example.com/page)\n"
                           "[preview](http://localhost:8000/)\n")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_insecure_http_autolink_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\nSource: <http://example.com/page>\n")
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("insecure http link", result.stdout)

    def test_https_autolink_passes(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\nSource: <https://example.com/page>\n"
                           "Preview: <http://localhost:8000/>\n")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_raw_html_links_are_checked(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n"
                           '<a href="http://example.com/page">source</a>\n'
                           '<a href="nope.md">missing</a>\n'
                           '<a href="https://example.com"></a>\n')
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("insecure http link", result.stdout)
            self.assertIn("broken link", result.stdout)
            self.assertIn("link without text", result.stdout)

    def test_raw_html_image_without_alt_fails(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n"
                           '<img src="https://example.com/x.png">\n'
                           '<img src="https://example.com/y.png" alt="diagram">\n')
            result = run(root)
            self.assertEqual(result.returncode, 1)
            self.assertIn("image without alt text", result.stdout)
            self.assertNotIn("y.png", result.stdout)

    def test_valid_raw_html_link_and_image_pass(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            make_kit(root, "# Kit\n"
                           '<a href="other.md#part-two">other</a>\n'
                           '<a href="https://example.com">site</a>\n'
                           '<img src="https://example.com/x.png" alt="diagram">\n'
                           '<!-- <a href="http://example.com/old">old</a> -->\n')
            (root / "other.md").write_text("# Other\n\n## Part Two\n",
                                           encoding="utf-8")
            result = run(root)
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

if __name__ == "__main__":
    unittest.main()
