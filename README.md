# Ghost Research Kit

> Free, honest research and presentation toolkit for students — phone-first, PC-friendly, no paywalls, no invented data.

**Who it's for:** students and independent creators who research complex topics (history, literature, games, lore, sport) and turn them into clear, source-checked presentations without paid software.

**What you get in 5 minutes:** copy a template, run a master prompt, label every claim `CONFIRMED / ESTIMATE / NOT DECLARED`, check sources, build phone-readable slides.

**Honesty note:** this is a new, small project. No download, user, or contributor numbers are claimed. Impact is the workflow itself, shared openly under MIT.

---

> **Free, honest research templates for students.** Separate confirmed facts, estimates, and not-declared gaps — on phone or PC, with no paywalls.

**Start in 2 minutes:** pick a template → log sources → label every claim → run the delivery checklist.

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status: New](https://img.shields.io/badge/Status-New%20project-orange.svg)](#honest-status)
[![Cost: Free](https://img.shields.io/badge/Cost-100%25%20Free-brightgreen.svg)](#principles)

Free, honest research templates, verification prompts, and slide workflows for students and creators—built to work on **Android phones and PCs** without credit systems or paywalls.

## Why It Exists

Most research and presentation guides assume desktop-only tools, paid AI tiers, or cluttered slides. `ghost-research-kit` gives you plain Markdown files you can copy, edit, and present from anywhere while separating **confirmed facts**, **estimates**, and **not declared** gaps.

It grew out of real study and storytelling projects covering military history, football, video games, Harry Potter, SCP Foundation, and Metro.

## Quick Start

### On Android (Browser or GitHub App)
1. Open the repository on GitHub in your mobile browser (or GitHub app).
2. Tap any file under `templates/` or `prompts/` and use **Copy raw contents** (or **Edit** to draft directly).
3. Paste into your notes app, Docs, or AI chat; keep slides big and scannable for phone reading.

### On PC (No Terminal Required)
1. Click **Code** -> **Download ZIP** (or open a file and click the **Copy** icon).
2. Extract the folder and open `.md` files in Notepad, Obsidian, VS Code, or Google Docs.
3. Duplicate a template from `templates/`, fill in your sources in `source-tracker.md`, and run the checklist before publishing.

## Folder Structure

| Folder | Purpose |
| :--- | :--- |
| `templates/` | Reusable dossier, slide outline, source tracker, and operational brief |
| `prompts/` | Copy-paste prompts for deep research, fact auditing, and phone-friendly slides |
| `examples/` | Complete sample lore/military-style battle analysis |
| `checklists/` | Pre-delivery quality check for contrast, font size, visuals, and labels |
| `docs/` | No-terminal upload guide (mobile & PC) and open-source grant application drafts |
| `tools/` | `check_kit.py` — stdlib-only checker for the standard MIT license, inline and reference-style links, heading anchors, required files, claim labels, orphan files not linked from this README, documents without exactly one title heading or with skipped heading levels, links without text, images without alt text, empty link targets (`[text]()` or `[text](#)`), table rows whose cell count differs from the header, duplicate or unused reference-link definitions, footnote references/definitions that do not match, links that escape the repository root or use an absolute path, files that are not valid UTF-8, external links over plain `http://` (inline, reference-style, or autolink; use `https://`), and raw HTML links/images (`<a href>` / `<img>`) checked like Markdown ones for https, broken targets, link text and alt text |

## Principles

- **Honesty first:** Label every claim as `CONFIRMED`, `ESTIMATE`, or `NOT DECLARED`. Never invent numbers or fake downloads.
- **Zero paywalls:** Plain text and Markdown only—no credit meters, subscriptions, or proprietary lock-in.
- **Mobile readability:** Short bullets, clear tables, large text, and one distinct visual per slide.
- **Source discipline:** No source, no certainty. Unverified lore or history stays clearly marked.

## Contributing

Contributions are welcome—especially clearer templates, better prompts, and additional examples. Read [CONTRIBUTING.md](CONTRIBUTING.md) and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## License

Released under the [MIT License](LICENSE).

## Author

**Matteo Cruciani** — Student and creator from Italy (`ghost-research-kit`).


## Table of contents
- [Why it exists](#why-it-exists)
- [Quick start](#quick-start)
- [What's inside](#whats-inside)
- [Examples](#examples)
- [Roadmap](ROADMAP.md)
- [Contributing](CONTRIBUTING.md)

## What's inside

| Need | File |
|---|---|
| Research dossier | `templates/research-dossier.md` |
| Source tracking | `templates/source-tracker.md` |
| Phone-readable slides | `templates/slide-outline.md` |
| Operational brief | `templates/operational-brief.md` |
| CV and job search | `templates/cv-and-job-search.md` |
| Deep research prompt | `prompts/deep-research-master-prompt.md` |
| Verification prompt | `prompts/verification-audit-prompt.md` |
| Presentation prompt | `prompts/phone-presentation-prompt.md` |
| Final check | `checklists/delivery-checklist.md` |
| One-page checklist (print/phone) | `checklists/one-page-checklist.md` |
| Guida rapida in italiano | `docs/guida-rapida-italiano.md` |
| Dossier di ricerca (italiano) | `templates/it/dossier-ricerca.md` |
| Presentazione da telefono (italiano) | `templates/it/presentazione-telefono.md` |
| Registro delle fonti (italiano) | `templates/it/registro-fonti.md` |
| Checklist di consegna (italiano) | `templates/it/checklist-consegna.md` |
| CV e ricerca lavoro (italiano) | `templates/it/cv-e-ricerca-lavoro.md` |
| Getting started in 5 minutes | `docs/getting-started-5-minutes.md` |
| FAQ | `docs/faq.md` |

## Examples
- [Battle of Hogwarts lore dossier](examples/battle-of-hogwarts-lore-dossier.md)
- [Metro D6 battle dossier](examples/metro-d6-battle-dossier.md)
- [School research dossier](examples/school-research-dossier.md)
- [Football tactics dossier](examples/football-tactics-dossier.md)
- [Esempio italiano: confrontare due offerte di lavoro](examples/esempio-italiano-confronto-offerte-lavoro.md)

## Honest status
New project, published 2026-12-19, built in public. No invented downloads,
stars, users, or impact claims. Usefulness first: clear templates, worked
examples, a runnable checker, and a strict no-fabrication rule.

Check the kit yourself (Python 3, no installs):

```bash
python3 tools/check_kit.py
python3 -m unittest discover -s tools -p 'test_*.py'
```
