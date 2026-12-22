#!/usr/bin/env python3
"""Check the kit: required files, internal Markdown links, claim labels.

Stdlib only, no network. Usage: python3 tools/check_kit.py [repo-root]
Exit code 0 = all checks pass, 1 = problems found (printed one per line).
"""
import re
import sys
from urllib.parse import unquote
from pathlib import Path

REQUIRED = [
    "README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "ROADMAP.md", "CHANGELOG.md", "SECURITY.md", "SUPPORT.md",
    "templates/research-dossier.md", "templates/source-tracker.md",
    "templates/slide-outline.md", "checklists/delivery-checklist.md",
]
LABELS = ("CONFIRMED", "ESTIMATE", "NOT DECLARED")
PLACEHOLDER = re.compile(r"\b(TODO|FIXME|XXX)\b|Lorem ipsum", re.IGNORECASE)
LINK = re.compile(r"\[[^\]]*\]\(([^)]+)\)")
FENCED = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems = []

    for rel in REQUIRED:
        if not (root / rel).is_file():
            problems.append(f"missing required file: {rel}")

    md_files = sorted(root.rglob("*.md"))
    for path in md_files:
        text = path.read_text(encoding="utf-8", errors="replace")
        if text.count("```") % 2:
            problems.append(f"unbalanced code fences: {path.relative_to(root)}")
        if PLACEHOLDER.search(text):
            problems.append(f"placeholder marker left in {path.relative_to(root)}")
        # Links shown as code examples are documentation, not real links.
        prose = INLINE_CODE.sub("", FENCED.sub("", text))
        for target in LINK.findall(prose):
            target = target.strip()
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            else:
                target = target.split(" ")[0]
            target = unquote(target.split("#")[0])
            if not target or target.startswith(("http://", "https://", "mailto:")):
                continue
            if not (path.parent / target).exists():
                problems.append(f"broken link in {path.relative_to(root)}: {target}")

    for example in sorted((root / "examples").glob("*.md")):
        text = example.read_text(encoding="utf-8", errors="replace").upper()
        missing = [label for label in LABELS if label not in text]
        if len(missing) == len(LABELS):
            problems.append(f"example without claim labels: {example.relative_to(root)}")
        elif missing:
            problems.append(
                f"example missing claim labels {', '.join(missing)}: "
                f"{example.relative_to(root)}")

    if problems:
        print(f"FAIL ({len(problems)} problems)")
        for problem in problems:
            print("-", problem)
        return 1
    print(f"OK: {len(md_files)} markdown files, required files present, "
          "internal links resolve, examples labelled.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
