---
name: revise-document
description: Full procedure for any change to the proposal or thesis documents (text, tables, figures, references), from reading past lessons to publishing and logging. Use for every thesis document change, however small.
---

# Revise a thesis document

Follow every step in order. Skipping steps caused the mistakes listed in `knowledge/lessons.md`.

1. **Understand the request.**
   - Restate the change in one line.
   - Read the related entries in `knowledge/decisions.md` and `knowledge/advisor-feedback.md`.
   - If the change contradicts a decision, ask Adi before continuing.
2. **Protect manual edits (L-017).** For each chapter you will rebuild, run `uv run python scripts/compare-published.py --verbose` from `thesis/`. It compares the published .docx files in the Kuliah folder with the current build. If the published file has edits that are not in the chapter script, show them to Adi and port them first.
3. **List what the change touches.**
   - Search `thesis/content/`, `thesis/tables/`, `figures/tools/`, and `pipeline/docs/` for the terms involved: table, column, or step names.
   - Write down every place that must change, so tables, figures, text, Chapter IV, and the design spec stay consistent (L-005, L-011).
   - If the change alters the system design, update `pipeline/docs/design-spec.md` in the same change.
4. **Edit the source.**
   - Change `thesis/content/<document>/chapter-<n>.md` and `thesis/tables/` (format in `thesis/content/README.md`). For figures, change the generator functions.
   - Never edit a PNG or a built .docx.
   - New references go through the `add-reference` skill first.
5. **Rewriting pass (L-015).**
   - Run the `humanizer` and `no-ai-slop` skills on every new or changed passage, applied to formal Indonesian.
   - Keep content, numbers, citations, and «…» placeholders unchanged.
   - Latar Belakang stays at three paragraphs or fewer.
6. **Build.**
   - Regenerate figures if their generator changed, then run `uv run python scripts/build.py` from `thesis/` (a full build, so page numbers chain correctly; L-012). The build stops on numbering problems; fix them in the content files. Add `--front-matter` or `--combined` when Adi wants those documents.
   - Note the new page ranges.
7. **Review with fresh eyes.** Run these in parallel and fix every blocker and fix-level finding, then rebuild:
   - the `thesis-reviewer` agent, with the changed sections and any old terms that must disappear;
   - the `layout-checker` agent, with the changed chapters and figures.
8. **Show Adi before publishing.**
   - Summarize the change in a few lines, with the new page ranges and any open question.
   - Run `uv run python scripts/publish.py <group> --reason "<alasan>" --dry-run` and show the plan.
   - Publish only after he agrees.
9. **Publish.**
   - Run the same command without `--dry-run`. Add `--figures` if figures changed.
   - If the revision folder's `CATATAN_REVISI.md` lists changes, append a short Indonesian line about this change.
10. **Log.**
    - Add an entry to `knowledge/revisions.md` with the date, change, page ranges, `_lama` folder, and the commit you are about to make.
    - Update `knowledge/progress.md` if open items changed.
    - Add a decision or a lesson if one arose.
    - Commit the workspace: `git add -A && git commit -m "<english summary>"`.
