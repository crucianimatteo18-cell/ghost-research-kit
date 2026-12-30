# Claude for Open Source — honest application record (v21, updated 2026-12-30)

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

## Verified metrics (checked 2026-12-30)
- Stars: 0
- Forks: 0
- Open pull requests: 0
- Open issues: 1 (self-created, "Add more worked examples")
- External contributors, dependents, registry downloads: not returned by
  the tools used in this check, so none are claimed. Installs/clones are
  likewise not exposed, so none are claimed.
- No external activity detected: every commit and the single issue are
  the maintainer's own.
- Remote head before this push: commit `973cb30`, verified 2026-12-30,
  matching the last synced snapshot exactly, so nothing was duplicated
  or overwritten.

## What changed since v20
- The checker now rejects links that escape the repository root
  (`../../outside.md` can exist on the author's disk yet is absent from
  the repository a reader downloads) and absolute-path links
  (`/docs/guide.md` points at the domain root on GitHub and breaks in
  forks and ZIP downloads), while parent links that stay inside the
  repository (`../README.md` from `docs/`) still pass. Three tests cover
  the new rule (33 total); the checker passes on the whole kit
  (55 Markdown files).
- The pending v19 and v20 batches (Italian CV template, empty-link-target
  checker rule, Italian worked example comparing two job offers) are
  published together with this record in one grouped push, because their
  single push attempts were interrupted.

## Field texts
The submitted field texts are unchanged from `docs/application-final-v4.md`:
reach and impact stated with the verified zeros above, planned use limited
to maintaining this toolkit in public, auditing sources, extending the
checker with tests, and learning programming properly. No users, downloads,
or impact are claimed beyond the workflow itself.
