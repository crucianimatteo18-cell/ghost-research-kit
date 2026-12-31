# Claude for Open Source — honest application record (v24, updated 2026-12-31)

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

## Verified metrics (checked 2026-12-31)
- Stars: 0
- Forks: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- External contributors, dependents, registry downloads: not returned by
  the tools used in this check, so none are claimed. Installs/clones are
  likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.
- Remote head before this push: commit `90f4cb1`, verified 2026-12-31,
  matching the last synced snapshot exactly, so nothing was duplicated
  or overwritten. The pending 2026-12-31 nightly batch (v23) is
  published together with this one in a single grouped push.

## What changed since v23
- The checker now also rejects plain-`http://` autolinks. An autolink
  such as `<http://example.com>` renders as a clickable link but
  bypassed the https rule that inline and reference-style links
  already had; localhost stays exempt for local previews, and
  autolinks already covered as link targets are not double-reported.
  Two tests cover the new rule (39 total); the checker passes on the
  whole kit (58 Markdown files).
- The README checker description now names the https rule, which the
  nightly batch had added to the checker without updating the README.

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
