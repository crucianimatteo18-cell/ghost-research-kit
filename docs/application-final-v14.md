# Claude for Open Source — honest application record (v14, updated 2026-12-26)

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

## Verified metrics (checked 2026-12-26)
- Stars: 0
- Forks: 0
- Watchers: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- External contributors, dependents, registry downloads: not returned by
  the tools used in this check, so none are claimed. Installs/clones are
  likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.

## What changed since v13
- New Italian delivery checklist, `templates/it/checklist-consegna.md`,
  linked from the README table and from step 5 of the Italian quick
  guide, so Italian-speaking students can run the pre-publish check
  (sources, labels, phone readability) in their own language.
- The checker now requires exactly one top-level heading per document
  and rejects skipped heading levels (H1 straight to H3), which break
  the outline phone readers and screen readers navigate by. Three new
  unit tests cover both rules and the valid nested case (22 tests
  total, all passing; the checker passes on the whole kit,
  46 Markdown files).
- The remote head before this batch was commit `3cf36db`, verified
  before pushing, and the files changed here matched it exactly, so
  nothing was duplicated or overwritten.

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
