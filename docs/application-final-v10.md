# Claude for Open Source — honest application record (v10, updated 2026-12-24)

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

## Verified metrics (checked 2026-12-24)
- Stars: 0
- Forks: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- Watchers, external contributors, dependents, registry downloads: not
  returned by the tools used in this check, so none are claimed.
  Installs/clones are likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.

## What changed since v9
- New Italian source-tracker template (`templates/it/registro-fonti.md`),
  completing the Italian set (dossier, phone presentation, source
  register); linked from the README and the Italian quick guide, whose
  step 3 previously sent Italian readers to the English tracker.
- The checker now also validates reference-style Markdown links:
  definitions (`[label]: target`) must resolve like inline links, and a
  full or collapsed reference (`[text][label]`, `[label][]`) without a
  matching definition is reported. Footnote definitions are ignored.
  Three new unit tests cover a broken definition, an undefined
  reference, and a valid reference (14 tests total, all passing; the
  checker passes on the whole kit).

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
