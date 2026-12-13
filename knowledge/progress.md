# Progress

Last updated: 2026-12-13

## Where things stand

- **Proposal, revision 1** (Chapters I–III) is complete and published in `Proposal/Revisi 1 (2026-12-04) - Masukan Pembimbing/Dokumen/`. It is waiting for the advisor's response.
- **Thesis draft, Chapters IV–V** is a skeleton with «…» placeholders (yellow highlight) for every result. It is published in `Skripsi/Draf Bab IV-V (2026-12-07) - Kerangka/Dokumen/`. Real numbers are filled in only after the pipeline runs (January–June 2027).
- **Pipeline implementation** has not started. The context package is in `pipeline/` (design spec, Chapter IV evidence checklist, Terraform spec).
- **Workspace** moved from claude.ai to Claude Code on 2026-12-13. Chapter text is now Markdown in `thesis/content/` with large tables in `thesis/tables/`. The build is identical to the published files (checked with `scripts/compare-published.py`).

## Current page ranges

| Chapter | Pages | Source |
|---|---|---|
| Proposal Bab I | 1–4 | content/proposal/chapter-1.md |
| Proposal Bab II | 5–17 | content/proposal/chapter-2.md |
| Proposal Bab III | 18–38 | content/proposal/chapter-3.md |
| Skripsi Bab IV (draft) | 39–52 | content/thesis/chapter-4.md |
| Skripsi Bab V (draft) | 53–54 | content/thesis/chapter-5.md |

`thesis/build/page-ranges.json` holds the values from the last full build.

## Open items

Thesis documents:
- [ ] Fix the inconsistency between Table 3.7 (hashing happens in staging) and Table 3.17 (`stg_zanbil` still lists the client IP). Recommended: staging keeps only `client_hash`.
- [ ] Decide whether to add Terraform to Table 3.18 (additional technology) and Table 3.19 (development environment), supporting KNF-06.
- [ ] Reference 33 (Rospricilia & Ma'ady): end page not found yet.
- [ ] Fill volume, issue, and pages in the Mendeley app for references 25–36 (the MCP cannot set them; values are in `references.md`).
- [ ] Remove old entries from the Mendeley folder "Proposal Skripsi": four Google Cloud web pages, Bangor (2008), Tarigan (2018).
- [ ] Table 3.5 needs real profiling numbers (January 2027).
- [ ] Front matter is generated (`build.py --front-matter` or `--combined`). Still needed:
  - advisor, examiner, and NIP details for `front_matter` in `thesis/config.yaml` (now «» placeholders);
  - Jadwal Kegiatan and Lampiran (with Daftar Lampiran), which are not generated yet.
- [ ] Ask the advisor: the guideline's proposal outline lists 1.6 Sistematika Penulisan, but the proposal template's table of contents does not. The proposal currently follows the template.
- [ ] Confirm with the advisor: the new title, UAT with two users and no SUS, and the assumptions (Apache time zone, OpenSSH year, mart keeps WARN and above only).

Pipeline (before and during implementation):
- [ ] Verify that the Zanbil data covers 22–26 January 2019 (used in UAT-02).
- [ ] Verify the Loghub CSV headers during profiling.
- [ ] Verify Dataform and Cloud Scheduler availability in `asia-southeast2`.

## Next steps

1. Finish the workspace setup on the Mac (see `README.md`) and make the first Git commit. MarkItDown and Firecrawl are already installed.
2. Wait for the advisor's response to revision 1. Record it in `advisor-feedback.md`.
3. Resolve the Table 3.7 / 3.17 inconsistency and the Terraform question, then publish an update to revision 1.
4. January 2027: download and profile the data, then start the pipeline (`pipeline/CLAUDE.md`).
