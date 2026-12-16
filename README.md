# From announcement to implementation: a pilot on AI-relevant infrastructure finance in Africa

**Exploratory research prototype | December 2026 | AI-assisted preparation; source audit, author review and local reproduction pending. Draft, not application-ready.**

This small, purposive study examines how public records describe financing for AI-relevant infrastructure. It is not a comprehensive observatory, an estimate of African investment or evidence of cash disbursement. The data are manually curated from public institutional disclosures and company announcements; no proprietary databases were used.

## Research questions
1. How do public sources distinguish plans, approvals, signed financing and implementation?
2. Which entity-resolution and aggregation rules prevent double counting?
3. How do the reported amounts change under alternative scope and evidence rules?

## Reproduce
From this directory, run `python analyze.py` (Python 3.10+, no third-party packages). This creates the linked case, financing, event and source tables, selected claims, summary and scenarios in results/. All amounts are in millions of original currency. No FX conversion is attempted. Use the source URLs and notes in data/claims.csv to audit each claim.

## Files
- data/claims.csv: 33 source-claim rows across 16 financing cases, including exclusions and nested amounts.
- methodology.md: sampling, taxonomy, evidence rules, deduplication and limitations.
- analyze.py: deterministic reconciliation, assertions and sensitivity scenarios.
- results/summary.json: calculated reference summary.
- report.md: concise research memo with interpretation.

## Main results
12 eligible numeric claims reduce to 10 selected transaction-level claims after reconciliation. No numeric actual disbursement claim was identified in the sample. This is a missing-data finding, not evidence that no money was disbursed.

The SEACOM example distinguishes a proposed USD 260m debt ceiling from the subsequently reported USD 207m package and its three included components. The same Proparco USD 20m loan is reported by two sources; it is retained once.

This prototype is AI-assisted and awaits independent author review. No affiliation with GCG or AidData is implied. Do not treat the sample or rubric as validated.
