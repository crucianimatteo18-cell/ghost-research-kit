# Claude for Open Source — honest application record (v25, updated 2027-01-01)

Repository: https://github.com/crucianimatteo18-cell/ghost-research-kit
Official pages checked 2026-12-20:
- https://claude.com/contact-sales/claude-for-oss
- https://www.anthropic.com/claude-for-oss-terms

## Status
The application was submitted by Matteo on 2026-12-20. Anthropic contacts
only approved applicants, so no reply date can be promised. Duplicate
applications are disregarded: do not apply again.

## Honest eligibility note
The terms require, for every applicant, a GitHub account in good standing
that is at least two years old, plus one Maintainer Track threshold or a
project the ecosystem meaningfully depends on (Ecosystem Impact Track).
This account and repository were created on 2026-12-19, so the two-year
gate is not met and the realistic chance is close to zero. This file keeps
the record honest; it does not soften that gate.

## Verified metrics (checked 2027-01-01)
- Stars: 0
- Forks: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- External contributors, dependents, registry downloads: not returned by
  the tools used in this check, so none are claimed. Installs/clones are
  likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.
- Remote head before this push: commit `d4fdde5`, verified 2027-01-01.
  The local copies of every file changed in this batch matched the
  remote copies exactly before editing, so nothing was duplicated or
  overwritten.

## What changed since v24
- The checker now checks raw HTML links and images
  (`<a href="...">` / `<img src="...">`) with the same rules as
  Markdown links: external targets must use `https://`, internal
  targets and anchors must resolve, links need visible text, and
  images need alt text. Raw HTML renders exactly like Markdown on
  GitHub, so it previously bypassed every one of those rules. HTML
  comments are ignored (they render nothing) and an `<a>` tag without
  `href` is treated as an anchor, not a link. Three tests cover the
  new rule (42 total); the checker passes on the whole kit
  (59 Markdown files).
- The README checker description now names the raw HTML rule.

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
