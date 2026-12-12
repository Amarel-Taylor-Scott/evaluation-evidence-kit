# Maintaining a release

## Review the inputs

The durable rule is [original records only](../NORTH_STAR.md). Verify the actual notebook, publisher page or report before opening a release change. Capture the origin, collection purpose, time, jurisdiction, locator, custodian, digest, rights, privacy, exposure and intended decision. Keep sensitive details outside version control. Exclude uncertain records. A missing source is a documented gap.

## Compare a candidate against the frozen edition

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m pytest -q
.venv/bin/python check.py
.venv/bin/python check.py --refresh
.venv/bin/python check.py --attachment "$REPORT_PATH" --refresh
```

The last command accepts the original Kaggle project ZIP or report HTML from the [published response audit](../evidence/README.md). Keep the file outside the checkout. The script parses it without executing markup. The regular offline check verifies frozen measurements. Refresh fetches the public issuer pages and reconstructs request hashes. No scheduled job calls a model or spends inference credits. The reviewed source inventory is separate from the original files.

## Triage failures

| Failure | Next action |
|---|---|
| Missing file, new file or digest change | Compare with the reviewed commit. Check who produced it. Never update the pin just to get a pass. |
| Missing question, changed passage or dead link | Confirm issuer, page version and meaning. Check for a transient outage. Preserve the last successful release and record when it was checked. |
| Request or response mismatch | Inspect provider version, ordering, cutoff, invalid replies and retry logs. Recompute against the same observation log before drawing conclusions. |
| Different notebook inputs | Stop publication. Compare the embedded bytes with the measured table and review the notebook source separately. The checker does not execute notebook code. |
| Label dispute or safety concern | Pause the affected claim. Have authorized reviewers resolve or document disagreement. Keep the person and sensitive text out of public issues. |

## Change control

1. Start a separate branch for the new edition. Preserve the old commit and document the reason for each addition, exclusion and metric change. No generated rows.
2. Define a separate source adapter and explicit checks for a new source type. Do not weaken the approved source list. Keep job settings and eligibility in external JSON. Exclude exposed originals from holdouts, including all derivatives.
3. Reconcile counts, permissions, errors and limitations with a second reviewer. A proposed benchmark must be identified as such. Avoid changing the grader after seeing a disputed evaluation.
4. Update the version, model and input references, reviewed digests, counts and documentation together. Review source and policy changes independently. A contributor who controls both can replace both. Review the diff against a trusted commit and restrict repository write access.
5. Run the commands above on a clean checkout. Inspect the CI log and a sample of original evidence, including a failure. Keep release identifiers and a date in the report.

The kit measures internal consistency. It does not provide independent attestation, guarantee that a changed source is trustworthy, adjudicate worker outcomes or configure branch protections for its users.
