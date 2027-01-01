#!/usr/bin/env python3
"""Check the kit: required files, standard MIT license, internal
Markdown links (inline and reference-style) and anchors, claim labels,
orphan files (templates/prompts/examples/checklists not in README),
exactly one top-level heading and no skipped heading levels in every
document (a clean outline for phone navigation and screen readers),
link text / image alt text (an empty link or image is invisible
to screen readers and phone users), empty link targets (``[text]()``
or ``[text](#)`` looks clickable but goes nowhere), Markdown tables whose rows
have a different cell count than the header (they render broken),
duplicate reference-link definitions (GitHub silently uses the
first one, so a second definition is dead text that can hide a
broken target), reference-link definitions nothing uses (dead
text that can hide a stale target nobody reviews), and footnote
references/definitions that do not match (a source note that
renders as raw [^1] text, or a definition nobody cites), and
links that escape the repository root or start with ``/`` (they
may resolve on the author's disk but break on GitHub, in a fork,
or in a downloaded ZIP), and files that are not valid UTF-8
(they render as replacement characters on GitHub and phones,
and silently corrupt accented Italian text saved in a legacy
encoding), and external links over plain ``http://`` (a source link
should be ``https://``: plain HTTP can be altered in transit, so
the page a reader opens may not be the page the author cited;
localhost is exempt for local previews; autolinks like
``<http://example.com>`` count too, they render as links), and
raw HTML links/images (``<a href=...>`` / ``<img src=...>`` render
exactly like Markdown links, so they must obey the same https,
broken-link, link-text and alt-text rules instead of bypassing them).

Stdlib only, no network. Usage: python3 tools/check_kit.py [repo-root]
Exit code 0 = all checks pass, 1 = problems found (printed one per line).
"""
import re
import sys
from html import unescape
from urllib.parse import unquote
from pathlib import Path

REQUIRED = [
    "README.md", "LICENSE", "CONTRIBUTING.md", "CODE_OF_CONDUCT.md",
    "ROADMAP.md", "CHANGELOG.md", "SECURITY.md", "SUPPORT.md",
    "templates/research-dossier.md", "templates/source-tracker.md",
    "templates/slide-outline.md", "checklists/delivery-checklist.md",
]
LABELS = ("CONFIRMED", "ESTIMATE", "NOT DECLARED")
MIT_PHRASES = (
    "MIT License",
    "Permission is hereby granted, free of charge",
    "to use, copy, modify, merge, publish, distribute, sublicense, and/or sell",
    "The above copyright notice and this permission notice shall be included",
    'THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND',
    "IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE",
)
PLACEHOLDER = re.compile(r"\b(TODO|FIXME|XXX)\b|Lorem ipsum", re.IGNORECASE)
LINK = re.compile(r"(!?)\[([^\]]*)\]\(([^)]*)\)")
# Reference-style links: a definition line "[label]: target" plus usages
# "[text][label]" or "[label][]". Footnotes "[^1]: ..." are not links.
REF_DEF = re.compile(r"^ {0,3}\[([^\]^][^\]]*)\]:\s*(\S+)", re.MULTILINE)
REF_USE = re.compile(r"!?\[[^\]]*\]\[([^\]]*)\]")
# Footnotes: a definition "[^label]: note" plus usages "[^label]".
FOOTNOTE_DEF = re.compile(r"^ {0,3}\[\^([^\]]+)\]:", re.MULTILINE)
FOOTNOTE_USE = re.compile(r"\[\^([^\]]+)\](?!:)")
# Autolinks "<https://example.com>" render as links without []() syntax.
AUTOLINK = re.compile(r"<(https?://[^>\s]+)>")
# Raw HTML renders like Markdown on GitHub: <a href="...">text</a> and
# <img src="..." alt="..."> must not bypass the link/image rules.
HTML_LINK = re.compile(r"<a\b([^>]*)>(.*?)</a\s*>", re.IGNORECASE | re.DOTALL)
HTML_IMG = re.compile(r"<img\b([^>]*?)/?>", re.IGNORECASE | re.DOTALL)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
HTML_TAG = re.compile(r"<[^>]+>")


def html_attr(attrs: str, name: str):
    """Value of an HTML attribute (double, single or unquoted), or None."""
    match = re.search(
        rf"\b{name}\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|([^\s>]+))",
        attrs, re.IGNORECASE)
    if not match:
        return None
    return next(group for group in match.groups() if group is not None)
FENCED = re.compile(r"^```.*?^```", re.MULTILINE | re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$", re.MULTILINE)


def slugify(heading: str) -> str:
    """GitHub-style anchor slug for a Markdown heading."""
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)
    text = text.replace("`", "").replace("*", "").replace("_", " ")
    text = re.sub(r"[^\w\- ]", "", text.strip().lower(), flags=re.UNICODE)
    return re.sub(r"\s+", "-", text)


def anchors_of(text: str) -> set:
    """All heading anchors in a document, with GitHub duplicate suffixes."""
    anchors, seen = set(), {}
    for heading in HEADING.findall(FENCED.sub("", text)):
        slug = slugify(heading)
        if slug in seen:
            seen[slug] += 1
            slug = f"{slug}-{seen[slug]}"
        else:
            seen[slug] = 0
        anchors.add(slug)
    return anchors


def table_problems(text: str) -> list:
    """Rows whose cell count differs from the table header.

    A row with too few or too many cells silently breaks the table on
    GitHub and on phones. Pipes inside inline code or escaped as \\| do
    not separate cells.
    """
    def cells(line):
        line = INLINE_CODE.sub("code", line.strip())
        line = line.replace("\\|", "")
        parts = line.split("|")
        if parts and not parts[0].strip():
            parts = parts[1:]
        if parts and not parts[-1].strip():
            parts = parts[:-1]
        return len(parts)
    problems, lines = [], FENCED.sub("", text).splitlines()
    i = 0
    while i < len(lines) - 1:
        header, sep = lines[i].strip(), lines[i + 1].strip()
        if "|" in header and re.fullmatch(r"[|:\- ]+", sep) and "-" in sep:
            expected = cells(header)
            if cells(sep) != expected:
                problems.append(
                    f"table separator has {cells(sep)} cells, "
                    f"header has {expected}: {header!r}")
            j = i + 2
            while j < len(lines) and "|" in lines[j] and lines[j].strip():
                if cells(lines[j]) != expected:
                    problems.append(
                        f"table row has {cells(lines[j])} cells, "
                        f"header has {expected}: {lines[j].strip()!r}")
                j += 1
            i = j
        else:
            i += 1
    return problems


def main() -> int:
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    problems = []

    for rel in REQUIRED:
        if not (root / rel).is_file():
            problems.append(f"missing required file: {rel}")

    license_path = root / "LICENSE"
    if license_path.is_file():
        # A truncated or reworded MIT text is not detected as MIT by GitHub
        # (it reports NOASSERTION), so require the standard phrases.
        license_text = " ".join(license_path.read_text(
            encoding="utf-8", errors="replace").split())
        for phrase in MIT_PHRASES:
            if " ".join(phrase.split()) not in license_text:
                problems.append(
                    f"LICENSE is not the standard MIT text: missing {phrase!r}")

    md_files = sorted(root.rglob("*.md"))
    texts = {}
    for path in md_files:
        raw = path.read_bytes()
        try:
            texts[path] = raw.decode("utf-8")
        except UnicodeDecodeError:
            # A legacy-encoding file (e.g. Windows-1252 from an old
            # editor) renders as replacement characters on GitHub.
            # Report it, then keep checking the rest with replacement
            # so one bad file does not hide other problems.
            problems.append(
                f"not valid UTF-8: {path.relative_to(root)} "
                "(re-save the file as UTF-8)")
            texts[path] = raw.decode("utf-8", errors="replace")
    anchors = {path.resolve(): anchors_of(text) for path, text in texts.items()}
    for path in md_files:
        text = texts[path]
        if text.count("```") % 2:
            problems.append(f"unbalanced code fences: {path.relative_to(root)}")
        if PLACEHOLDER.search(text):
            problems.append(f"placeholder marker left in {path.relative_to(root)}")
        # Every document needs a title heading, so it reads standalone on
        # GitHub and in search results. Files under .github/ are exempt:
        # GitHub inserts the pull-request template into a page that
        # already has a title, so it correctly starts at H2.
        rel = path.relative_to(root)
        headings = [(len(m.group(1)), m.group(2)) for m in re.finditer(
            r"^(#{1,6})\s+(\S.*?)$", FENCED.sub("", text), re.MULTILINE)]
        titles = [h for h in headings if h[0] == 1]
        if rel.parts[0] != ".github" and not titles:
            problems.append(f"no top-level heading (# Title) in {rel}")
        elif len(titles) > 1:
            problems.append(
                f"more than one top-level heading (# Title) in {rel}: "
                f"{len(titles)} found")
        # Skipping a level (H1 straight to H3) breaks the document
        # outline that phone readers and screen readers navigate by.
        for (level, _), (next_level, heading) in zip(headings, headings[1:]):
            if next_level > level + 1:
                problems.append(
                    f"skipped heading level in {rel}: "
                    f"H{level} then H{next_level} ({heading!r})")
        for problem in table_problems(text):
            problems.append(f"{problem} in {rel}")
        # Links shown as code examples are documentation, not real links.
        # Replace inline code with a word, not nothing: a link whose label
        # is code ([`path.md`](path.md)) still has visible text.
        prose = INLINE_CODE.sub("code", FENCED.sub("", text))

        def check_target(target, exact=False):
            target = target.strip()
            if target in ("", "#"):
                # [text]() and [text](#) render as links that go
                # nowhere: the reader taps and nothing happens.
                problems.append(
                    f"empty link target in {path.relative_to(root)}")
                return
            if target.startswith("<") and ">" in target:
                target = target[1:target.index(">")]
            elif not exact:
                # Markdown allows a title after the target; an HTML
                # href value is the whole target, spaces included.
                target = target.split(" ")[0]
            file_part, _, fragment = target.partition("#")
            file_part = unquote(file_part)
            if file_part.startswith("http://"):
                host = file_part[len("http://"):].split("/")[0].split(":")[0]
                if host not in ("localhost", "127.0.0.1"):
                    # A cited source over plain HTTP can be altered in
                    # transit: the reader may not see the cited page.
                    problems.append(
                        f"insecure http link in {path.relative_to(root)}: "
                        f"{file_part} (use https://)")
                return
            if file_part.startswith(("https://", "mailto:")):
                return
            if file_part.startswith("/"):
                # /docs/x.md points at the domain root on GitHub, not
                # at this repository, and breaks in forks and ZIPs.
                problems.append(
                    f"absolute-path link in {path.relative_to(root)}: "
                    f"{file_part} (use a relative path)")
                return
            dest = (path.parent / file_part) if file_part else path
            if file_part:
                # ../../outside.md can exist on the author's disk yet
                # is not in the repository a reader downloads.
                try:
                    dest.resolve().relative_to(root.resolve())
                except ValueError:
                    problems.append(
                        f"link escapes repository root in "
                        f"{path.relative_to(root)}: {file_part}")
                    return
            if not dest.exists():
                problems.append(f"broken link in {path.relative_to(root)}: {file_part}")
            elif fragment and dest.suffix == ".md":
                if unquote(fragment).lower() not in anchors.get(dest.resolve(), set()):
                    problems.append(
                        f"broken anchor in {path.relative_to(root)}: "
                        f"{file_part}#{fragment}")

        # Autolinks bypass []() syntax, so scan for them separately,
        # skipping the ones already covered as inline-link or
        # reference-definition targets.
        bare = REF_DEF.sub("", LINK.sub("", prose))
        for target in AUTOLINK.findall(bare):
            check_target(target)
        for bang, label, target in LINK.findall(prose):
            if not label.strip():
                kind = "image without alt text" if bang else "link without text"
                problems.append(f"{kind} in {path.relative_to(root)}: {target}")
            check_target(target)
        # Raw HTML links/images render exactly like Markdown ones, so
        # they get the same checks; HTML comments render nothing and
        # are ignored. An <a> without href is an anchor, not a link.
        html_prose = HTML_COMMENT.sub("", prose)
        for attrs, inner in HTML_LINK.findall(html_prose):
            href = html_attr(attrs, "href")
            if href is None:
                continue
            inner_text = HTML_TAG.sub("", inner).strip()
            inner_img_alt = any(
                (html_attr(img_attrs, "alt") or "").strip()
                for img_attrs in HTML_IMG.findall(inner))
            if not inner_text and not inner_img_alt:
                problems.append(
                    f"link without text in {path.relative_to(root)}: {href}")
            check_target(unescape(href), exact=True)
        for attrs in HTML_IMG.findall(html_prose):
            src = html_attr(attrs, "src")
            alt = html_attr(attrs, "alt")
            if alt is None or not alt.strip():
                problems.append(
                    f"image without alt text in {path.relative_to(root)}: {src}")
            if src is None:
                problems.append(
                    f"image without src in {path.relative_to(root)}")
            else:
                check_target(unescape(src), exact=True)
        # Reference definitions must resolve like inline links, and every
        # full/collapsed reference usage needs a matching definition
        # (labels match case-insensitively, whitespace collapsed).
        def norm(label):
            return " ".join(label.split()).lower()
        definitions = {}
        for label, target in REF_DEF.findall(prose):
            # GitHub uses the first definition of a label and ignores
            # later ones, so a duplicate can hide the target the author
            # meant to change. Report it instead of silently overwriting.
            if norm(label) in definitions:
                problems.append(
                    f"duplicate link reference definition [{label}] in "
                    f"{path.relative_to(root)}")
            else:
                definitions[norm(label)] = target
            check_target(target)
        used = set()
        for match in REF_USE.finditer(prose):
            label = match.group(1)
            if not label:  # collapsed reference: label is the link text
                label = match.group(0).split("]")[0].lstrip("![")
            used.add(norm(label))
            if norm(label) not in definitions:
                problems.append(
                    f"undefined link reference [{label}] in "
                    f"{path.relative_to(root)}")
        # A definition no link uses is dead text: it still looks
        # maintained, but its target is never rendered or reviewed,
        # so it can quietly go stale. Report it for removal.
        for label in definitions:
            if label not in used:
                problems.append(
                    f"unused link reference definition [{label}] in "
                    f"{path.relative_to(root)}")
        # Footnotes carry sources in a dossier: a reference with no
        # definition renders as raw text on GitHub, and a definition
        # nothing cites is a source note nobody can reach.
        footnote_defs = {}
        for label in FOOTNOTE_DEF.findall(prose):
            if norm(label) in footnote_defs:
                problems.append(
                    f"duplicate footnote definition [^{label}] in "
                    f"{path.relative_to(root)}")
            else:
                footnote_defs[norm(label)] = label
        footnote_used = set()
        for label in FOOTNOTE_USE.findall(prose):
            footnote_used.add(norm(label))
            if norm(label) not in footnote_defs:
                problems.append(
                    f"undefined footnote [^{label}] in "
                    f"{path.relative_to(root)}")
        for key, label in footnote_defs.items():
            if key not in footnote_used:
                problems.append(
                    f"unused footnote definition [^{label}] in "
                    f"{path.relative_to(root)}")

    for example in sorted((root / "examples").glob("*.md")):
        text = example.read_text(encoding="utf-8", errors="replace").upper()
        missing = [label for label in LABELS if label not in text]
        if len(missing) == len(LABELS):
            problems.append(f"example without claim labels: {example.relative_to(root)}")
        elif missing:
            problems.append(
                f"example missing claim labels {', '.join(missing)}: "
                f"{example.relative_to(root)}")

    # A template nobody can find from the README might as well not exist:
    # every user-facing file must be mentioned (link or code path) there.
    readme_path = root / "README.md"
    if readme_path.is_file():
        readme_text = readme_path.read_text(encoding="utf-8", errors="replace")
        for folder in ("templates", "prompts", "examples", "checklists"):
            for path in sorted((root / folder).rglob("*.md")):
                rel = path.relative_to(root).as_posix()
                if rel not in readme_text:
                    problems.append(f"not linked from README.md: {rel}")

    if problems:
        print(f"FAIL ({len(problems)} problems)")
        for problem in problems:
            print("-", problem)
        return 1
    print(f"OK: {len(md_files)} markdown files, required files present, "
          "standard MIT license, internal links and anchors resolve, "
          "examples labelled, no orphan user-facing files, "
          "every document with one title and a clean heading outline, "
          "every link and image labelled with a real target, "
          "table rows match their header, "
          "no duplicate or unused reference-link definitions, "
          "footnotes matched, no link escapes the repository, "
          "every file valid UTF-8, external links over https, "
          "raw HTML links and images checked like Markdown ones.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
