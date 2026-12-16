# From announcement to implementation
## A pilot measurement framework for AI-relevant infrastructure finance in Africa
December 2026 | AI-assisted exploratory research memo; author verification pending.

### Problem
Investment announcements, project costs and financing transactions are frequently described using the same language, although they represent different financial events. A public observatory needs to preserve this distinction before estimating capital flows.

### Design
A purposive sample of 16 cases and 33 source-specific claims was compiled from official IFC and World Bank publications, Proparco project records and corporate announcements. A transaction-centric schema preserves amount type, native currency, financing stage, geography, infrastructure layer, scope and evidence. Explicit source URLs allow record-level audit. Inspired by OECD cash-flow terminology and AidData's project-status and triangulation approach, the prototype distinguishes broad enabling infrastructure from explicit AI-linked infrastructure and mixed-scope programs. See methodology.md for the codebook.

### Results
12 eligible numeric claims reconcile to 10 selected claims (2 repeated eligible observations removed). 8 mixed-scope amount claims are excluded from target-infrastructure sums, and 3 financing ceilings are retained separately. No numeric actual disbursement amount was documented among the collected claims. This is an evidence gap, not a zero-flow finding.

| Currency | Stage | Scope | Selected reported amount (millions) |
|---|---|---|---:|
| USD | announced | enabling | 40 |
| USD | signed | enabling | 702 |
| ZAR | announced | direct | 5,400 |
| ZAR | signed | enabling | 200 |

These are convenience-sample reported amounts, not market estimates. Currency and stage are deliberately not combined.

### Three measurement lessons
**SEACOM:** IFC project 46239 describes a proposed debt package of up to USD 260m. Its June 2023 release reports a USD 207m package including USD 70m own-account, USD 42.24m mobilized through MCPP and USD 94.76m from banks. Adding these components to the package would count the same financing twice. The USD 53m difference between the proposed ceiling and reported package is not evidence of failed disbursement.

**WIOCC:** IFC and Proparco each describe the USD 20m Proparco loan in 2024. The same transaction is retained once. The USD 10m and ZAR 200m IFC legs remain separate; no exchange rate assumption is made. The later USD 65m facility and USD 300m subscription agreement are separate financing events, not necessarily distinct physical projects.

**AI attribution:** The Microsoft/G42 Kenya USD 1bn initiative covers infrastructure alongside research and training, so its envelope cannot be counted as AI infrastructure financing. Microsoft South Africa's ZAR 5.4bn cloud/AI expansion plan has explicit AI linkage but is still an announced plan with unknown AI-only share. World Bank digital programs and multi-sector funds are similarly kept outside infrastructure-attributable totals.

### Implications and limitations
The strongest methodological result is the need for claim-level provenance and non-additive amount types. The sample is small, selected for illustration and dominated by DFI/corporate disclosures; it does not support inference about all African investment or actual capital deployment. Entity links and evidence labels were manually curated in an AI-assisted pass; there is no independent coder or formal entity matching validation. The next step is a pre-specified sampling protocol across development finance and private sources, independent verification of transaction links and collection of actual disbursement and construction milestones.

### Primary sources and reproducibility
Every input row contains the original public URL, publisher, evidence description and classification decision. See data/claims.csv and methodology.md for references and analyze.py for reproduction. This memo reports computed descriptive results from the curated input, not a peer-reviewed study.
