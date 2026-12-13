# Decisions

Append only. The full original log (Indonesian) is in `archive/konteks-skripsi-2026-12-13.md`, section 8.

### D-001 Dataform for the transform step (2026-10-15)
- Decision: transformations use Dataform (SQLX) with assertions, not Python on Cloud Run or Dataprep.
- Reason: assertions measure data quality, the code lives in Git and can be replicated, Dataprep is a partner product with an unclear future, and Ghani & Kurniawan [13] already used Dataprep, so Dataform sets this work apart.
- Status: confirmed by Adi.

### D-002 Latar belakang has at most three paragraphs (2026-10-15)
- Status: confirmed by Adi.

### D-003 Citation and reference rules (2026-10-23, 2026-11-28)
- Decision: IEEE citations through Mendeley Cite only. At least 15 references, published 2021–2026, journals, proceedings, or theses; no blogs or web pages. Every reference goes into Mendeley (folder "Proposal Skripsi" plus the topic folder) and is cited as a real Mendeley citation. Citations are never typed by hand.
- Status: confirmed by Adi (standing rule).

### D-004 Diagrams in draw.io, black and white (2026-11-28)
- Decision: every thesis diagram is a draw.io file plus a PNG export, black and white, Times New Roman. Edit the .drawio (or its generator), never the image.
- Status: confirmed by Adi (standing rule). Implementation-repo diagrams use the Excalidraw skill instead (D-019).

### D-005 One chapter per file (2026-12-02)
- Decision: each chapter is its own .docx and .pdf, with its own bibliography. Page numbers continue across files.
- Status: confirmed by Adi.

### D-006 Public data instead of office data — "Kombinasi A" (2026-12-04)
- Decision: after the advisor's feedback, the research uses three public sources:
  - S1: Loghub-2.0 Apache and OpenSSH;
  - S2: Zanbil Nginx access log;
  - S3: GitHub Status incidents API.
  
  Online Boutique, GKE, k6, and fault injection are dropped.
- Reason: the scope was too large for six months; the advisor suggested public data from more than one source.
- Status: confirmed by Adi. The new title is pending advisor approval.

### D-007 One folder per proposal revision (2026-12-04)
- Decision: each revision gets `Proposal/Revisi N (YYYY-MM-DD) - <keterangan>/` with `CATATAN_REVISI.md`, `Dokumen/`, `Diagram/`, and `Sumber/`. A new revision never overwrites an old folder.
- Status: confirmed by Adi (standing rule).

### D-008 UAT instead of SUS (2026-12-07)
- Decision: acceptance testing is scenario-based UAT by two cloud engineers (U01, U02) with no Likert questionnaire. Black-box testing is still required.
- Reason: the guideline requires UAT or SUS; the example TRPL thesis uses technical acceptance criteria.
- Status: confirmed by Adi. Still part of revision 1; the SUS version is in `_lama (versi SUS 2026-12-04)`. Pending advisor.

### D-009 Thesis chapters follow the example thesis pattern (2026-12-07)
- Decision: Chapters IV–V follow the pattern of the TRPL thesis by I Putu Suwidnyana Putra (2026), used as a pattern only and not cited. Each figure is followed by a "Berdasarkan Gambar 4.x" paragraph. Section 4.1.8 traces one S2 entry end to end. Black-box tables use the columns "Skenario (Masukan)" and "Hasil yang Diharapkan (Keluaran)".
- Status: confirmed by Adi.

### D-010 S3 is fetched for two weeks (2026-12-08)
- Decision: 14 daily runs in the first two weeks of February 2027, reduced from eight weeks.
- Status: confirmed by Adi.

### D-011 S2 comes from Kaggle (2026-12-08)
- Decision: download Zanbil from Kaggle `eliasdabbas/web-server-access-logs` (CC0, one 3.5 GB `access.log`). The Harvard Dataverse file is restricted.
- Status: confirmed by Adi. See L-013.

### D-012 Chapter II covers every notation used in Chapter III (2026-12-08)
- Decision: Chapter II has theory for every method and notation used in Chapter III, including flowchart, architecture diagram, use case diagram, and ERD symbol tables with draw.io symbol images.
- Status: confirmed by Adi.

### D-013 Tests without formulas (2026-12-09)
- Decision: hypotheses use pass/fail criteria only:
  - H1: row reconciliation;
  - H2: zero assertion violations in the mart, and fewer problem rows than in staging;
  - H3: all black-box cases pass and all UAT scenarios are accepted.
  
  Equations 2.1–2.7 and the 99% / 98% thresholds are removed.
- Status: confirmed by Adi. See L-010.

### D-014 Rejection happens in staging, not in the load job (2026-12-10)
- Decision: raw holds data as received. Rows that fail parsing go to `rejected_row` with a reason. H1 has two stages: source equals raw, and raw equals loaded plus rejected.
- Status: confirmed by Adi.

### D-015 UAT with measurable criteria (2026-12-10)
- Decision: test users write the numbers they see; the researcher compares them with a BigQuery answer query. UAT-02 uses the 5xx filter for 22–26 January 2019.
- Status: confirmed by Adi.

### D-016 ERD names in English (2026-12-10)
- Decision: all table, column, and category names in English. The thesis text stays Indonesian.
- Status: confirmed by Adi.

### D-017 Raw and staging layers designed explicitly (2026-12-10)
- Decision: Table 3.17 defines the raw and staging tables. Bab III tables 3.18–3.23 were renumbered.
- Status: confirmed by Adi. Open: L-011.

### D-018 Terraform with YAML-first stacks for infrastructure (2026-12-13)
- Decision: one root module per component under `terraform/env/production/<stack>/`. Wrapper modules wrap official Google modules. Only the production environment.
- Status: confirmed by Adi. Not yet in the proposal (open item).

### D-019 Implementation context in English, lowercase-dash names (2026-12-13)
- Decision: every file in the workspace and the pipeline repo is in English, with lowercase-dash names, except names a tool requires and the published thesis deliverables. Repository diagrams use the Excalidraw diagram skill.
- Status: confirmed by Adi.

### D-020 Work continues in Claude Code with subagents and a knowledge base (2026-12-13)
- Decision:
  - The workspace lives at `~/Projects/pnb/undergraduate-thesis`, outside the Google Drive-synced Kuliah folder.
  - Published documents still go to the Kuliah folder.
  - Narrow subagents handle review, research, test runs, and citations.
  - This knowledge base replaces `KONTEKS_SKRIPSI.md`.
  - The workspace folder was renamed from `skripsi` to `bachelor-thesis`, then to `undergraduate-thesis` on 2026-12-13, so that the folder name matches the term "undergraduate thesis" used throughout the documentation.
- Status: confirmed by Adi.

### D-021 MarkItDown for documents, Firecrawl for public web pages (2026-12-13)
- Decision:
  - Documents are converted to Markdown with MarkItDown before reading.
  - Visual content is handled with `pdftoppm`, `pdfimages`, or the `word/media/` folder of a .docx, because MarkItDown does not extract embedded images.
  - Public pages that need no sign-in are scraped with Firecrawl, with WebFetch as the fallback.
  - MarkItDown replaces Pandoc for comparing .docx text.
- Status: confirmed by Adi.

### D-022 README files in uppercase (2026-12-13)
- Decision: every README file is named `README.md` (uppercase, the common convention). This is an exception to the lowercase-dash file name rule (D-019).
- Status: confirmed by Adi.

### D-023 Chapter text in Markdown, large tables in YAML, citekeys for citations (2026-12-13)
- Decision:
  - Chapter text moved from Python strings to `thesis/content/<document>/chapter-<n>.md`, one sentence per line, in a small Markdown dialect (`thesis/content/README.md`).
  - Tables with long cells, section rows, or symbol images moved to `thesis/tables/<document>/table-<chapter>-<n>-<slug>.yaml`.
  - Citations use citekeys (`[@zhu2023loghub]`) stored in `refs.json`.
  - File and folder names are English; the content stays exactly as published.
- Reason: prose inside Python strings was hard to read, review, and diff.
- Check: `scripts/compare-published.py` showed all five chapters identical to the published files after the move (text, XML apart from random IDs, citation data, images, PDF pages and text).
- Status: confirmed by Adi.

### D-024 Raw rows, test fixtures, and repository visibility (2026-12-13)
- Decision:
  - Evidence with source rows as received goes to `pipeline/evidence/private/`, ignored by Git. The committed copy and the thesis show masked IPs.
  - Test fixtures are synthetic, with IP addresses only from RFC 5737 documentation ranges.
  - The pipeline repository is private on GitHub.
- Reason: original S2 lines carry visitor IPs, and the design promises that no original IP is kept outside raw and staging (KNF-03).
- Status: confirmed by Adi.

### D-025 Figure files named by English ID (2026-12-13)
- Decision:
  - Workspace figure and symbol files are named by lowercase English IDs, for example `system-architecture.png` and `erd-entity.png`.
  - `thesis/figures/manifest.yaml` holds each ID's Indonesian label, its chapter, and the revision suffix.
  - `publish.py` renames the files to the campus naming when publishing, so the Kuliah folder keeps names such as `Gambar 3.4 Arsitektur Sistem (Bab III Revisi 1).png`.
  - A new revision changes only `revision` in the manifest.
- Check: the build stayed identical to the published documents. The regenerated figures were identical to the old files (66 files). The 58 planned published names matched the files already in the Kuliah folder.
- Status: confirmed by Adi.

### D-026 Generated front matter and a combined build (2026-12-13)
- Decision:
  - `scripts/build.py` has two modes. Supervision mode builds one file per chapter, plus an optional front matter file. Final mode builds one combined document, as the guideline requires.
  - The combined document has the cover (page i, not shown), Roman-numbered front pages, Arabic pages from Bab I, and one global Daftar Pustaka.
  - Daftar Isi, Daftar Tabel, and Daftar Gambar are generated from the content files. Their page numbers come from the built PDFs.
  - Every build checks table and figure numbering and cross-references first.
- Check:
  - The chapter files stayed identical to the published ones.
  - The front matter file and the combined document gave the same page numbers for all 82 list entries.
  - The combined bibliography has 32 entries for 109 citations.
- Status: confirmed by Adi.
