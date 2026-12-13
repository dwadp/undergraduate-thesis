---
name: new-revision
description: Start a new proposal revision (Revisi N) or a new thesis draft stage after advisor feedback, setting up the Kuliah folder, config, figure names, and knowledge entries. Use when Adi brings new advisor feedback that requires a new revision.
---

# Start a new revision

1. **Record the feedback.**
   - Add an entry to `knowledge/advisor-feedback.md` with the date, the source (for example a WhatsApp screenshot path), and a table of points, each with status "open".
   - Save the screenshot or file into the new revision folder in step 3.
2. **Agree on the plan.**
   - Propose how each point will be addressed.
   - Mark the points that need decisions and ask Adi.
   - Record agreed decisions in `knowledge/decisions.md`.
3. **Create the folder** in the Kuliah folder: `Proposal/Revisi <N> (<YYYY-MM-DD>) - <keterangan>/` with `Dokumen/`, `Diagram/`, and `Diagram/Simbol Bab II/`. For the thesis, use `Skripsi/<Draf ...> (<YYYY-MM-DD>) - <keterangan>/` with `Dokumen/`. Never reuse or rename an old revision folder.
4. **Write `CATATAN_REVISI.md`** there in short Indonesian. It covers the basis for the revision, the planned changes, the decisions to confirm, and the folder contents.
5. **Update `thesis/config.yaml`.**
   - Set the new `publish_dir`.
   - Change `file_pattern` to the new suffix, for example `(Revisi 2)`.
6. **Update figure names.** Set `revision: Revisi <N>` in `figures/manifest.yaml`. Workspace figure files keep their IDs; only the published names change. Check the result with `publish.py ... --figures --dry-run`.
7. **Do the changes** with the `revise-document` procedure. The first publish into an empty folder archives nothing.
8. **Log.** Add a new section to `knowledge/revisions.md` and update `knowledge/progress.md`.
