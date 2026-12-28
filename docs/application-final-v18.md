# Claude for Open Source — honest application record (v18, updated 2026-12-28)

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

## Verified metrics (checked 2026-12-28)
- Stars: 0
- Forks: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- External contributors, dependents, registry downloads: not returned by
  the tools used in this check, so none are claimed. Installs/clones are
  likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.

## What changed since v17
- The checker now matches footnote references to their definitions:
  an undefined footnote renders as raw text on GitHub, a duplicate
  definition hides which source note wins, and an unused definition is
  a source nobody can reach. Two new unit tests cover it (29 tests
  total, all passing; the checker passes on the whole kit).
- The pending 2026-12-27 nightly batch (table cell-count checker,
  application record v15), daily batch (duplicate reference-definition
  checker, application record v16) and 2026-12-28 nightly batch (unused
  reference-definition checker, application record v17), whose pushes
  were interrupted, are published together with this batch in one
  grouped push. The remote head before this push was commit `69e62c6`,
  verified before pushing, matching the last synced snapshot exactly,
  so nothing was duplicated or overwritten.

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
