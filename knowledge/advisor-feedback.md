# Advisor and lecturer feedback

People:
- Advisor: Bu Wisswani.
- Research methodology lecturer: Ni Ketut Pradani Gayatri Sarja, S.Kom., M.Kom (course MKK2658302602).

## 2026-12-04 — Advisor, via WhatsApp

Source: `Proposal/Revisi 1 (2026-12-04) - Masukan Pembimbing/Masukan Pembimbing (WhatsApp 2026-12-04).png`

| # | Point | Response | Status |
|---|---|---|---|
| 1 | The scope is too large for six months | Reduced to three public sources and one GCP project (D-006) | addressed in revision 1 |
| 2 | Take public data from the web, from more than one source (for example an Excel file plus web A plus web B) | S1 Loghub CSV, S2 Zanbil log text, S3 GitHub Status JSON | addressed |
| 3 | ETL into a structure you design yourself | Raw, staging, and mart star schema (D-014, D-016, D-017) | addressed |
| 4 | Show the data in a dashboard | Looker Studio dashboard (Figure 3.7) | addressed |
| 5 | Measure that data appears and is cleaner than the raw data | H1 reconciliation and H2 staging-versus-mart violation counts (D-013) | addressed |
| 6 | Office data is not needed | No office data or systems | addressed |
| 7 | Kaggle is fine if its contents are read first | S2 from Kaggle (D-011); profiling planned for January 2027 | in progress |
| 8 | Be clear about which errors are read from each source | Table 3.1 column "error yang dibaca" | addressed |
| 9 | The proposal does not name its data sources | Table 3.1 and section 3.1.4 | addressed |

Questions to ask at the next meeting:
- Is the new title approved?
- Is UAT with two test users and no SUS enough?
- Are the transformation assumptions acceptable: Apache time zone, OpenSSH year, and the mart keeping WARN and above only?
