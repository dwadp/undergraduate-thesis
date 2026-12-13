# CLAUDE.md: thesis workspace

This workspace holds everything for the undergraduate thesis of I Dewa Made Adi Perdana Putra (NIM 2615444004, Sarjana Terapan, an applied undergraduate degree in software engineering technology, Politeknik Negeri Bali):

- `thesis/`: the proposal and thesis documents (.docx and .pdf), built from Markdown chapter files, with their tables, figures, and references. Rules in `thesis/CLAUDE.md`.
- `pipeline/`: the implementation repository (its own Git repository, pushed to GitHub and connected to Dataform). Rules in `pipeline/CLAUDE.md`.
- `knowledge/`: the long-term memory of this work. How it works is in `knowledge/README.md`.

**Title:** PENGEMBANGAN DATA PIPELINE ETL BERBASIS DATAFORM UNTUK INTEGRASI DATA LOG ERROR MULTISUMBER PADA GOOGLE CLOUD PLATFORM (pending advisor approval).

Current state and the lessons from past mistakes are always loaded:

@knowledge/progress.md
@knowledge/lessons.md

## Session protocol

1. **Start.** Read the progress and lessons above. Run `git status` in the workspace and in `pipeline/` to see uncommitted work. If the request touches a chapter, table, or figure, also read the matching entries in `knowledge/decisions.md` and `knowledge/advisor-feedback.md`.
2. **During work.**
   - When Adi corrects something, or you find a mistake you made, add a lesson right away with the `log-lesson` skill. Do not wait for the end of the session.
   - When Adi decides something, add it to `knowledge/decisions.md`.
3. **End.** Run the `wrap-up` skill before the session ends or when Adi says he is done. It updates `progress.md`, `revisions.md`, and the other knowledge files, and commits the workspace.

## Rules for every task

1. **Language.**
   - Context files, code, comments, commit messages, and knowledge files are written in English.
   - Thesis content is formal Indonesian (Bahasa Indonesia baku) following the campus guideline.
   - Reply to Adi in the language he writes in.
2. **File names.**
   - Workspace files and folders are lowercase with dashes.
   - Exceptions:
     - names a tool requires (`CLAUDE.md`, `SKILL.md`, `Dockerfile`, `workflow_settings.yaml`, `pyproject.toml`, dotfiles);
     - `README.md`, which is uppercase by convention;
     - Python modules that are imported (underscores allowed);
     - BigQuery table names in `.sqlx` files;
     - published thesis files and figures, which keep the campus naming (for example `Proposal Skripsi Bab I_2615444004_I Dewa Made Adi Perdana Putra (Revisi 1).docx` and `Gambar 3.4 Arsitektur Sistem (Bab III Revisi 1).drawio`).
3. **Never delete or overwrite Adi's files.**
   - In the Kuliah folder, an older version is moved into a `_lama (<alasan> <YYYY-MM-DD>)` folder first. `thesis/scripts/publish.py` does this.
   - In the workspace, rely on Git history instead of backup copies.
4. **Never invent results.** Every number in Chapter IV comes from a saved query or command output (`pipeline/evidence/`). Placeholders stay as «…» until then.
5. **Every new or changed passage of thesis text** goes through the `humanizer` and `no-ai-slop` skills without changing content, numbers, or citations (L-015).
6. **References** only go through the `add-reference` skill: Mendeley first, then `refs.json`, then `knowledge/references.md`. Never type a citation by hand.
7. **Ask before anything irreversible or costly.** This includes:
   - publishing over files Adi may have edited in Word;
   - `terraform apply`;
   - `bq load`;
   - deleting cloud resources;
   - anything that spends money.
8. **Check before claiming.** Verify facts about GCP services, datasets, and the campus guideline against a source (L-006). Say clearly when something could not be verified.

## Reading documents and web pages

**Documents (PDF, DOCX, PPTX, XLSX, HTML, EPUB):**
- Convert to Markdown with MarkItDown first, then read the Markdown:

  ```
  markitdown "<file>" -o /tmp/<name>.md
  ```

  This saves context compared with reading binary files directly. It applies to the guideline, templates, the example thesis, reference papers, and published .docx files.
- MarkItDown returns text and tables only. It does not extract embedded images, and its image description and OCR features need a paid LLM API, so do not enable them. For anything visual:
  - **Page layout, figures, scanned pages:** render with `pdftoppm -r 70 -png -f <page> -l <page> "<pdf>" /tmp/page`, then open the PNG with Read.
  - **Embedded images from a PDF:** `pdfimages -png "<pdf>" /tmp/img`.
  - **Embedded images from a .docx:** they are in `word/media/` inside the file; list them with `unzip -l` and extract with `unzip -j "<docx>" "word/media/*" -d /tmp/media`.

**Web pages:**
- Public pages that need no sign-in, especially static pages such as documentation, registries, and dataset pages: use Firecrawl.
  - Run `firecrawl scrape "<url>" > .cache/web/<short-name>.md`, then read the parts you need.
  - Use `firecrawl map` or `firecrawl crawl` only when several pages of one site are needed, and keep crawls small because they use credits.
- Fall back to WebFetch when Firecrawl is not installed, is out of credits, or fails on a page.
- Pages behind a sign-in (Kaggle downloads, the GCP console, Mendeley web) are not scraped. Use the official CLI or API (`kaggle`, `gcloud`, `bq`, the Mendeley MCP) or ask Adi.
- `.cache/` is ignored by Git. Facts that matter go into `knowledge/` with their source URL.

## Subagents (`.claude/agents/`)

Subagents work in their own context and return a summary. Use them for narrow jobs that are read-heavy or produce long output. Keep the main session for decisions, edits to the source of truth, and anything Adi must approve. Subagents do not start other subagents. Models are set per agent: opus for reviews and evidence checks, sonnet for research, citations, and layout, haiku for running commands.

| Agent | Model | Use it to | Writes |
|---|---|---|---|
| `thesis-reviewer` | opus | Check changed thesis text against the guideline, the design spec, cross-references between tables and figures, and AI-writing patterns | nothing |
| `layout-checker` | sonnet | Render built PDFs and changed figures to images and report layout problems | `thesis/build/review/` only |
| `citation-keeper` | sonnet | Find, de-duplicate, and add references in Mendeley; check year, type, retraction, and volume/issue/pages | Mendeley, `thesis/refs/refs.json`, `knowledge/references.md` |
| `spec-reviewer` | opus | Check pipeline changes against `pipeline/docs/terraform-spec.md`, `design-spec.md`, and naming and comment rules | nothing |
| `docs-researcher` | sonnet | Look up official documentation: module versions and inputs, region availability, IAM requirements, dataset licenses | nothing |
| `test-runner` | haiku | Run black-box tests, profiling, reconciliation queries, and builds; return a short summary and evidence paths | `pipeline/evidence/` and `thesis/build/` only |
| `evidence-auditor` | opus | Confirm that every number in the Chapter IV draft has an evidence file | nothing |

A review must be done by an agent that did not write the change. After any thesis change, run `thesis-reviewer` and `layout-checker`. After any pipeline change, run `spec-reviewer`.

## Skills (`.claude/skills/`)

| Skill | When |
|---|---|
| `revise-document` | Any change to proposal or thesis text, tables, or figures (the full procedure) |
| `add-reference` | A new source is needed |
| `new-revision` | The advisor returns feedback that starts a new proposal revision, or a new thesis draft stage begins |
| `log-lesson` | A mistake is found or Adi corrects something |
| `wrap-up` | End of every session |
| `humanizer`, `no-ai-slop` | Rewriting passes on new or changed text |
| `excalidraw-diagram` | Diagrams inside the pipeline repository (not thesis figures; see D-004) |

Word and PDF work uses the `docx` and `pdf` skills when they are available (see `README.md`).

## Where things are

| What | Where |
|---|---|
| Published documents (Google Drive-synced) | `~/Documents/Kuliah PNB JTI - RPL 2026 - 2027/` (set in `thesis/config.yaml`) |
| Campus guideline and templates | `Pedoman Skripsi TRPL 2026.pdf`, `Template Proposal Skripsi Software Engineering.docx/.pdf`, `Template Skripsi Software Engineering.docx` in the Kuliah folder |
| Example thesis (pattern only, never copied or cited) | `Skripsi/Draf Bab IV-V (2026-12-07) - Kerangka/Contoh/` in the Kuliah folder |
| Advisor feedback screenshots | inside each revision folder in the Kuliah folder |
| Original context file (Indonesian, archived) | `knowledge/archive/konteks-skripsi-2026-12-13.md` |
