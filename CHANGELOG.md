# Changelog

## Unreleased
- 2026-12-30 (daily): checker now rejects Markdown files that are not valid UTF-8 (a legacy-encoding file renders as replacement characters on GitHub and corrupts accented Italian text), while valid UTF-8 accented text still passes, with tests (35 total); honest application record v22 (metrics re-verified 2026-12-30: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-29 and 2026-12-30 nightly batches are published together with this one in a single grouped push
- 2026-12-30 (nightly): checker now rejects links that escape the repository root and absolute-path links (both can look fine on the author's disk but break on GitHub, in a fork, or in a downloaded ZIP), while parent links staying inside the repository still pass, with tests (33 total); honest application record v21 (metrics re-verified 2026-12-30: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-29 nightly and daily batches are published together with this one in a single grouped push
- 2026-12-29 (daily): Italian worked example `examples/esempio-italiano-confronto-offerte-lavoro.md` (comparing two seasonal job offers with CONFIRMED / ESTIMATE / NOT DECLARED, clearly labelled fictional data, ready-to-send question message), linked from README and the Italian quick guide; honest application record v20 (metrics re-verified 2026-12-29: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-29 nightly batch is published together with this one in a single grouped push
- 2026-12-29 (nightly): Italian CV and job-search template `templates/it/cv-e-ricerca-lavoro.md` (real experience only, applications register with verified listing link, pay and board/lodging marked NOT DECLARED when the listing does not state them), linked from README and the Italian quick guide; checker now rejects empty link targets (`[text]()` or `[text](#)` render as links that go nowhere), with test (30 total); honest application record v19 (metrics re-verified 2026-12-29: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-28 (daily): checker now matches footnote references to their definitions (undefined, duplicate, or unused footnotes fail, so a source note cannot render as raw text or sit uncited), with tests (29 total); honest application record v18 (metrics re-verified 2026-12-28: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-27 nightly/daily and 2026-12-28 nightly batches are published together with this one in a single grouped push
- 2026-12-28 (nightly): checker now rejects reference-link definitions that no link uses (dead text whose target is never rendered or reviewed, so it can quietly go stale), with test (27 total); honest application record v17 (metrics re-verified 2026-12-28: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-27 nightly and daily batches are published together with this one in a single grouped push
- 2026-12-27 (daily): checker now rejects duplicate reference-link definitions (GitHub silently uses the first, so a second definition can hide the target the author meant to change), with test (26 total); honest application record v16 (metrics re-verified 2026-12-27: 0 stars/forks, 1 self-created issue, 0 PRs); the pending 2026-12-27 nightly batch is published together with this one
- 2026-12-27 (nightly): checker now rejects Markdown table rows and separators whose cell count differs from the header (they render broken on GitHub and phones); pipes inside inline code or escaped do not count as separators, with tests (25 total); honest application record v15 (metrics re-verified 2026-12-27: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-26 (nightly): Italian delivery checklist `templates/it/checklist-consegna.md`, linked from README and the Italian quick guide; checker now requires exactly one top-level heading per document and rejects skipped heading levels (H1 straight to H3 breaks phone/screen-reader navigation), with tests (22 total); honest application record v14 (metrics re-verified 2026-12-26: 0 stars/forks/watchers, 1 self-created issue, 0 PRs)
- 2026-12-25 (daily): checker now rejects links without text and images without alt text (invisible to screen readers), with tests (19 total); a link whose label is inline code still counts as labelled; ROADMAP de-duplicated (two "Next 30 days" sections merged, no milestone changed); honest application record v13 (metrics re-verified 2026-12-25: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-25 (nightly): checker now requires a top-level heading in every document (`.github/` templates exempt, they start at H2 by design), with tests (17 total); honest application record v12 (metrics re-verified 2026-12-25: 0 stars/forks, 1 self-created issue, 0 PRs); the interrupted 2026-12-24 daily batch is published together with this one
- 2026-12-24 (daily): checker now reports orphan user-facing files (templates/prompts/examples/checklists not mentioned in README), with test (15 total); it caught `templates/cv-and-job-search.md`, now linked from the README table; honest application record v11 (metrics re-verified 2026-12-24: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-24 (nightly): Italian source-register template `templates/it/registro-fonti.md`, linked from README and Italian quick guide; checker now validates reference-style links (definitions must resolve, undefined references reported), with tests (14 total); honest application record v10 (metrics re-verified 2026-12-24: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-23 (daily): restored the standard MIT license text (the truncated version was detected by GitHub as NOASSERTION, verified 2026-12-23); checker now requires the standard MIT phrases, with test (11 total); honest application record v9 (metrics re-verified 2026-12-23: 0 stars/forks/watchers, 1 self-created issue, 0 PRs)
- 2026-12-23 (nightly): checker now validates internal heading anchors (same-file and cross-file, GitHub-style slugs with duplicate suffixes), with tests (10 total); honest application record v8 (metrics re-verified 2026-12-23: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-22 (daily): checker ignores links inside code fences/inline code and resolves angle-bracket and percent-encoded link targets, with tests (8 total); honest application record v7
- 2026-12-22: checker now requires all three claim labels (CONFIRMED / ESTIMATE / NOT DECLARED) in every example and names the missing ones, with test; added printable one-page checklist, linked from README; honest application record v6 (metrics re-verified 2026-12-22: 0 stars/forks, 1 self-created issue, 0 PRs)
- 2026-12-21: checker rejects leftover placeholder markers, with test; honest application record v5 (submitted 2026-12-20, metrics re-verified 0 stars/forks); README links Italian phone template, getting-started and FAQ
- Added unit tests for tools/check_kit.py (broken link, unlabelled example, missing file)
- Added Italian phone-presentation template templates/it/presentazione-telefono.md
- README: title aligned to Ghost Research Kit, football example linked, test command added
- Published v4 to GitHub (first push after v3)
- Added Italian quick-start guide docs/guida-rapida-italiano.md, linked from README
- v4: renamed to ghost-research-kit to match the public repository
- Added tools/check_kit.py (stdlib-only link/label checker, tested)
- Added Italian dossier template templates/it/dossier-ricerca.md
- Updated application texts with dated, verified metrics (0 stars/forks)
- Expanded README with table of contents and file map
- Added roadmap, security policy, support guide
- Added GitHub issue and pull request templates
- Added Metro D6 and school research examples
- Added honest eligibility and application notes

## 0.1.0 - planned
- First public release of templates, prompts, examples, checklist
## v3 — 2026-12-20
- Clearer README opening, 5-minute getting started, FAQ
- Football tactics example, CV/job-search template
- Example-request issue template, final honest application texts v3
