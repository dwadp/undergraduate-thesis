# Lessons

Mistakes that already happened in this thesis, and the rule that prevents each one. Read before any change. Add a new entry as soon as a mistake is found or Adi corrects something (format in `knowledge/README.md`).

### L-001 Plain-text "[1]" was read as a citation (2026-11-28)
- What happened: a table cell containing "[1]" as ordinary text was turned into a Mendeley citation.
- Cause: the old builder converted every `[n]` pattern in chapter text into a citation marker.
- Rule: cite only with citekeys, `[@key]`. Since 2026-12-13, plain `[1]` is ordinary text (D-023).
- Check: `grep -n "\[@" thesis/content thesis/tables -r` lists every citation; an unknown citekey stops the build.

### L-002 Asterisks appeared in captions (2026-12-02)
- What happened: table and figure captions with italic words showed literal `*` characters.
- Cause: caption helpers do not parse `**`/`*` markup the same way body text does.
- Rule: write captions only as the caption line of a table or figure block, never as bold markup. Look at the rendered caption after any caption change.
- Check: search the built PDF text for `*`: `pdftotext file.pdf - | grep -n '\*'`.

### L-003 Mendeley Cite synced slowly or not at all (2026-10-24)
- What happened: Mendeley Cite hung on the proposal file but worked on an empty file.
- Cause: old add-in data (`word/webextensions/*` and its relationships) stored inside the .docx.
- Rule: the builder removes web extension parts; never add them back or copy them from another file.
- Check: `unzip -l file.docx | grep -i webextension` returns nothing.

### L-004 Bibliography lacked volume, issue, and pages (2026-10-24)
- What happened: syncing Mendeley Cite did not fill volume, issue, or pages in the bibliography.
- Cause: the bibliography is built from the citation data stored in the .docx, and the Mendeley MCP cannot set these fields in the library.
- Rule: every entry in `thesis/refs/refs.json` must carry volume, issue, and page in `itemData`. Record values that still need manual entry in the Mendeley app as an open item.
- Check: the `citation-keeper` agent reports any reference missing these fields.

### L-005 Leftovers from an old design survived a redesign (2026-12-10)
- What happened: after switching to tests without formulas, old terms remained: "Rasio (%)" in Table 3.4, `nilai_persen` in the ERD, «nilai» in Chapter IV, "nilai setiap dimensi" in KF-05 and BB-09, and RM2 still asked "seberapa besar peningkatan".
- Cause: changes were made section by section without a final sweep.
- Rule: after any design change, list the old terms and search `thesis/content/`, `thesis/tables/`, the figure generators, and `pipeline/docs/` for them before publishing. Run the `thesis-reviewer` agent with that list.
- Check: `grep -rn -i "<old term>" thesis/content thesis/tables thesis/figures/tools pipeline/docs` returns nothing unintended.

### L-006 A wrong technical claim reached the text (2026-12-10)
- What happened: the text claimed the BigQuery load job adds line numbers. It does not.
- Cause: the behaviour was assumed, not checked.
- Rule: verify every claim about a GCP service against official documentation before writing it. Ask the `docs-researcher` agent when unsure, and say so when a claim cannot be verified.
- Check: each technical claim added in a change has a source or a confirmed test.

### L-007 A sentence described behaviour the design does not have (2026-12-10)
- What happened: Chapter III said rows were "fixed during transformation or recorded as rejected", but the design never fixes rows.
- Cause: a plausible sentence was written without checking it against the design.
- Rule: every statement about the system must match `pipeline/docs/design-spec.md`. If the text needs something the design lacks, raise it as a decision first.
- Check: the `thesis-reviewer` agent compares changed text with the design spec.

### L-008 Diagram labels overlapped and an arrow jogged (2026-12-08, 2026-12-10)
- What happened: in Figure 3.4 the raw-layer label overlapped the cylinder text, and an edge between the quality and dashboard boxes had a visible jog.
- Cause: coordinates were changed without looking at the rendered PNG.
- Rule: after regenerating any figure, open the PNG and check labels, arrows, and spacing before inserting it.
- Check: the `layout-checker` agent views every changed figure.

### L-009 Text sounded unsure of its own method (2026-12-10)
- What happened: a paragraph about social desirability bias made the UAT sound unreliable.
- Cause: a risk was described without a measurable control.
- Rule: describe tests through criteria fixed before testing and compared with query results. Keep ethics statements in the ethics section.
- Check: `thesis-reviewer` flags hedging paragraphs in method sections.

### L-010 Formulas were invented for the tests (2026-12-09)
- What happened: Equations 2.1–2.7 and the 99% / 98% thresholds had no source in the literature and were removed.
- Cause: quantitative formulas were created to look rigorous.
- Rule: use pass/fail criteria set in advance, following accepted practice and the TRPL example thesis. Any formula needs a citation.
- Check: no new equation without a reference.

### L-011 Two tables disagreed about the same thing (2026-12-13, open)
- What happened: Table 3.7 says IPs are hashed in staging; Table 3.17 lists `client_ip` in `stg_zanbil`.
- Cause: a table was added later without cross-checking related tables.
- Rule: when a table or figure names a table, column, or step, check every other table and figure that names it.
- Check: `thesis-reviewer` runs a cross-reference pass on every change.

### L-012 Page numbers drifted after edits (recurring)
- What happened: chapter start pages changed whenever content grew or shrank.
- Cause: start pages were set by hand.
- Rule: always run `python scripts/build.py` (full build) after a content change. Never type start pages by hand.
- Check: `thesis/build/page-ranges.json` matches the published PDFs.

### L-013 A data source turned out to be restricted (2026-12-08)
- What happened: the Zanbil log on Harvard Dataverse is restricted; only the Kaggle copy is downloadable.
- Cause: availability was not checked before writing the source into the proposal.
- Rule: confirm that a dataset can actually be downloaded, and under which license, before citing it as a data source.
- Check: the download link and license are recorded in `decisions.md`.

### L-014 A withdrawn article was nearly cited (2026-11)
- What happened: Li et al. 2022 "Enjoy your observability" had been withdrawn.
- Rule: check retraction status. References must be journals, proceedings, or theses from 2021–2026; no blogs or web pages.
- Check: `citation-keeper` checks year, type, and retraction for every new reference.

### L-015 Rewriting passes were skipped (2026-12-08)
- What happened: Adi had to ask whether humanizer and no-ai-slop had been run on new text.
- Rule: run both skills on every new or changed passage before publishing, without changing content, numbers, or citations.
- Check: the `revise-document` skill includes this step; `thesis-reviewer` reports AI-writing patterns it finds.

### L-016 Paths broke after a folder rename (2026-12-08)
- What happened: renaming the Kuliah folder invalidated paths in notes and scripts.
- Rule: paths come only from `thesis/config.yaml` (`kuliah_dir`) or the `KULIAH_DIR` environment variable.
- Check: `grep -rn "/Users/\|Documents/Kuliah" thesis/builder thesis/content thesis/scripts` returns nothing.

### L-017 Manual Word edits could be overwritten (standing risk)
- What happened: none yet, but a rebuild replaces the published .docx.
- Rule: before rebuilding a document, run `scripts/compare-published.py --verbose`. If Adi edited the published file in Word, port the edits into `content/` or `tables/` first and confirm with him.
- Check: the `revise-document` skill runs this comparison.
