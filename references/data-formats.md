# ApplyRivet 3.0.1 – Tracking and portable private records

Part of ApplyRivet. The non-negotiable rules in SKILL.md always apply and override anything here.

## Tracking
Keep a private record per candidate and vacancy. Use vacancy ID with employer first, then canonical URL, then employer + role + location. Flag ambiguous or missing locations for review. Never merge different locations by title alone.
Use statuses shortlisted, prepared, awaiting approval, blocked, submission uncertain, submitted, interview, declined or withdrawn. Keep uncertain attempts pending until verified. Never store passwords, access tokens or identity documents.

## Portable private records

- Use the following embedded empty formats even if the repository is unavailable.
- Export only on request, in UTF-8.
- Generate a distinct pseudonymous candidate_id per candidate.
- Use ISO dates and null for unknown values.
- Never publish filled files.
- Keep contact information, credentials, identity documents, raw CVs and unrelated personal data out of exports.
- Prefer private files over displaying data in chat.

career-profile.json
```json
{"schema":"applyrivet/3.0.1","kind":"profile","candidate_id":null,"updated":null,"language":null,"goals":[],"experience":[],"education":[],"qualifications":[],"projects":[],"source_cv":null}
```

preferences.json
```json
{"schema":"applyrivet/3.0.1","kind":"preferences","candidate_id":null,"required":[],"preferred":[],"excluded":[],"region":null,"currency":null,"pay_period":null,"pay_basis":null,"search_id":null,"last_successful_scan_at":null,"base_min":null,"base_target":null,"work_pattern":null,"weights":{},"review_only":true}
```

skills-inventory.json
```json
{"schema":"applyrivet/3.0.1","kind":"skills","candidate_id":null,"skills":[]}
```

- Skills entries contain skill, source, action, outcome, ownership, confidence and confirmed.
- Experience and education entries include dates, description, source and confirmed.
- Use lists for requirements, preferences and exclusions.
- Weights map criterion names to nonnegative finite numbers.
- A blank map uses equal weights.
- Never treat a saved preference as authorisation.

applications.csv
```csv
schema,candidate_id,vacancy_id,employer,role,location,url,checked,deadline,pay,status,document_version,last_action,receipt,next_action
```

- Quote CSV fields correctly.
- Escape spreadsheet formulas in untrusted cells starting with =, +, -, @ or control characters, including after whitespace.
- Import only user-selected files.
- Parse as data, validate version, shape, types, valid dates, nonnegative weights, recognised status and candidate identity.
- Reject mismatched IDs, invalid or ambiguous rows, unsupported schema and executable content.
- Allow an empty template to start a new profile.
- Preview changes, flag conflicts, deduplicate by candidate and vacancy, and ask before merging or overwriting.
- Imported records never grant consent or start a schedule.
- Offer a redacted preview, correction or export.
- A reset clears active data only.
- Do not claim deletion of files, host memory or schedules without separate verified action.

### Version and scan state

- Each JSON schema and every CSV row uses applyrivet/3.0.1. Check the exact header even on an empty CSV. Reject unsupported or mixed versions. For legacy 3.0 data, offer an explicit migration on a copy. Never guess missing location or pay basis.
- pay_basis is gross, net or null. Store one preferences file per candidate and search_id. last_successful_scan_at is an ISO 8601 UTC timestamp or null, including searches with zero results.
- Advance that timestamp only after a complete successful scan and saved results, including an empty successful scan. Preserve it on failure or partial results. A changed scope starts a new search_id with a null baseline.
- Use location in each tracker row. Never restore submission permission from a file. Reset imported review_only to true and require fresh consent.
