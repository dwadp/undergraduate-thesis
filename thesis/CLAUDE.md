# CLAUDE.md: thesis documents

The proposal (Bab I–III) and the thesis (Bab IV–V, later the full skripsi) are built from Markdown, not edited directly in Word:
- Chapter text lives in `content/<document>/chapter-<n>.md`; large tables live in `tables/<document>/*.yaml`.
- `builder/content.py` renders each chapter with the template engine in `builder/wx.py`, including real Mendeley Cite citations.
- LibreOffice then converts each .docx to PDF.

The content format is specified in `content/README.md`. Read it before editing a chapter.

## Commands

Run from `thesis/` with `uv run`:

```
uv run python scripts/build.py                  # all chapters, .docx + .pdf, page numbers chained
uv run python scripts/build.py --only III       # one chapter (start page from the last full build)
uv run python scripts/build.py --front-matter   # chapters + separate front matter file (supervision)
uv run python scripts/build.py --combined       # one document: front matter, all chapters, one bibliography
uv run python scripts/build.py --all            # chapters, front matter file, and combined document
uv run python scripts/compare-published.py      # compare the build with the published documents
uv run python figures/tools/generate-figures.py # regenerate thesis figures (.drawio + .png)
uv run python figures/tools/generate-symbols.py # regenerate the Chapter II symbol images
uv run python scripts/publish.py proposal --reason "<alasan>" [--figures] [--front-matter] [--combined] [--dry-run]
uv run python scripts/publish.py thesis --reason "<alasan>" [--dry-run]
```

- `build.py` checks table and figure numbering and cross-references first (`builder/checks.py`); a problem stops the build.
- It writes to `build/` (not committed) and records page ranges in `build/page-ranges.json`. The front matter file goes to `build/<group>/front-matter/`, the combined document to `build/<group>/combined/`.
- `publish.py` copies the build into the Kuliah folder.
  - It moves existing files into `_lama (<alasan> <tanggal>)` first, and never overwrites.
  - The reason is a short Indonesian label, matching the existing `_lama` folders.
  - Always run it with `--dry-run` first and show Adi the plan.

## Layout

| Path | Contents |
|---|---|
| `config.yaml` | Student identity, Kuliah folder, file name patterns, publish folders, chapter sources, build order |
| `content/proposal/chapter-{1,2,3}.md` | Proposal Bab I–III |
| `content/thesis/chapter-{4,5}.md` | Skripsi Bab IV and V (draft with «…» placeholders) |
| `tables/<document>/table-<chapter>-<n>-<slug>.yaml` | Tables with long cells, section rows, or symbol images |
| `builder/content.py` | Parser and renderer for the content format |
| `builder/wx.py` | WordprocessingML template engine, Mendeley citation renumbering, bibliography |
| `builder/paths.py` | All paths; nothing else may hardcode a path (L-016) |
| `builder/checks.py` | Numbering and cross-reference checks |
| `builder/front.py` | Cover, approval pages, Daftar Isi, Daftar Tabel, Daftar Gambar |
| `builder/assemble.py` | Front matter file and combined document; finds page numbers in the built PDFs |
| `builder/pages.py` | PDF text search used for page numbers |
| `template/base/` | Unpacked base .docx (styles, page setup, section properties) |
| `refs/refs.json` | Citation data (Mendeley IDs and CSL itemData) keyed by builder number |
| `figures/manifest.yaml` | Figure and symbol IDs with their Indonesian labels and the revision suffix used in published names |
| `figures/tools/` | draw.io generators and the PNG renderer |
| `figures/output/` | Current thesis figures as `<id>.drawio`, `<id>.xml`, `<id>.png` |
| `figures/symbols/` | Symbol images for the notation tables in Chapter II, as `<id>.drawio`, `<id>.png` |

## Writing chapter content

The full format is in `content/README.md`. The most important points:
- Write one sentence per line. A blank line starts a new paragraph.
- Use `*italic*` for foreign terms and `«text»` for content that does not exist yet.
- Cite with citekeys: `[@zhu2023loghub]`, or `[@a; @b]` for several. Plain `[1]` is ordinary text.
- Use a YAML table file when cells are long. Keep the caption line in the chapter file.
- Use `blank_line_after=false` only when a `::: note` follows a table directly.
- Figures are written as `![caption](<file.png>){width=13}`; the caption is printed in bold and its italic words render correctly.

## Formatting rules (Pedoman Skripsi TRPL 2026 and the Software Engineering template)

Page and type:
- A4 paper. Margins: left 3.5 cm; right, top, and bottom 2.5 cm.
- Times New Roman 12, line spacing 1.5, justified.
- Page numbers bottom right. Bab I starts on page 1. Each chapter file continues the numbering; bibliography pages are not counted.

Headings:
- Chapter titles in capitals, bold, centered ("BAB I" / "PENDAHULUAN").
- Subsection titles in title case, bold, left-aligned, two spaces between number and title, 6 pt after.

Notes, foreign terms, and tables:
- Bibliography: single spacing, 6 pt after.
- Foreign terms are italic.
- One blank single-spaced line after every table, except when a "Keterangan" note sits directly under it.

Proposal structure:
- Sampul, Lembar Persetujuan, Lembar Pengesahan, Daftar Isi/Tabel/Gambar/Lampiran.
- Bab I: 1.1 Latar Belakang (**at most three paragraphs**), 1.2 Perumusan Masalah, 1.3 Batasan Masalah, 1.4 Tujuan Penelitian (as many objectives as research questions), 1.5 Manfaat Penelitian (academic and practical). No Sistematika Penulisan in the proposal.
- Bab II: 2.1 Penelitian Sebelumnya, 2.2 Landasan Teori. Every method and notation used in Bab III must have theory here (D-012).
- Bab III: 3.1 Objek dan Metode Penelitian, 3.2 Analisis Kondisi Eksisting, 3.3 Rancangan Penelitian, 3.4 Rancangan Implementasi dan Pengujian, 3.5 Hasil yang Diharapkan.
- Then Jadwal Kegiatan, Daftar Pustaka, and Lampiran.

Thesis structure (Template Skripsi Software Engineering):
- Bab I adds 1.6 Sistematika Penulisan.
- Bab IV: 4.1 Hasil Implementasi Sistem, 4.2 Hasil Pengujian Sistem (with the UAT scenario table), 4.3 Analisis Implementasi dan Pengujian Sistem.
- Bab V Penutup: 5.1 Kesimpulan, 5.2 Saran.
- The thesis also has Abstrak (Indonesian and English) and Kata Pengantar, and Jadwal Kegiatan after Bab V.
- At least 40 pages of body text across Bab I–V.

Testing:
- Testing must include functional testing (black-box) and user acceptance (UAT).

Content consistency:
- Names of tables, columns, layers, and test cases must match `pipeline/docs/design-spec.md`.
- When one table or figure changes, check every other place that mentions the same thing (L-011).

## Two build modes

- **Supervision (per chapter).** Each chapter is its own file with its own bibliography, and page numbers continue across files (D-005).
  - `--front-matter` adds one separate front matter file: cover, approval pages, and the lists.
  - The list page numbers are taken from the chapter PDFs.
- **Final (combined).** `--combined` builds one document, as the guideline requires for submission:
  - the cover counts as page i but shows no number;
  - the front matter uses lowercase Roman numerals;
  - Bab I starts at page 1 in Arabic numerals;
  - every chapter starts on a new page;
  - there is one Daftar Pustaka at the end, with citation numbers running across all chapters.

  The document is rebuilt until the page numbers in the lists stop changing.
- **Content of the front matter.**
  - Front pages come from `front_pages` in `config.yaml`. Their text comes from the `front_matter` section: title lines, year, advisors, examiners, and coordinator.
  - Names that are not known yet stay as «» placeholders.
  - The lists are generated from `content/`. Never type them by hand.
- **Not yet configured.** The thesis group has no front pages yet. Kata Pengantar, Abstrak, and Pernyataan Keaslian are added when the full thesis is written.
- **Not generated yet.** Jadwal Kegiatan and Lampiran (with Daftar Lampiran) are not generated.

## Citations and references

- IEEE style through Mendeley Cite. The builder writes real content controls (`MENDELEY_CITATION_v3_…` plus `MENDELEY_BIBLIOGRAPHY`), and Mendeley renumbers them from [1] in each file.
- New references only through the `add-reference` skill (D-003). Every `refs.json` entry needs a `citekey`, plus volume, issue, and page (L-004).
- Citekey format: first author's family name, year, and first significant title word, lowercase ASCII, for example `zhu2023loghub`.
- The builder strips Word web extension parts so that Mendeley Cite syncs quickly (L-003). Do not add them back.

## Figures (D-004)

- Thesis figures are draw.io diagrams in black and white:
  - `fillColor=#FFFFFF;strokeColor=#111827;fontColor=#111827`;
  - `fontFamily=Times New Roman`, `fontSize=14` (edge labels 13);
  - orthogonal rounded connectors;
  - standard flowchart shapes;
  - Indonesian labels with foreign terms in `<i>`.
- To change a figure, edit its function in `figures/tools/generate-figures.py` (or `generate-symbols.py`) and regenerate. Never edit a PNG. The chapter file refers to the PNG by file name.
- The renderer `drawio2png.py` draws basic shapes and orthogonal connectors with Playwright at 3× scale. Set `CHROME_PATH` to use a local Chrome. For stencils it cannot draw, export from the draw.io app (PNG, zoom 300%, border 10).
- Look at every regenerated PNG before using it (L-008).
- Workspace files are named by English ID, for example `system-architecture.png` and `erd-entity.png`.
- `figures/manifest.yaml` maps each ID to its Indonesian label and chapter. `publish.py --figures` copies the files to the Kuliah folder as `<label> (Bab <chapter> <revision>)`, for example `Gambar 3.4 Arsitektur Sistem (Bab III Revisi 1).png`, the naming used there since revision 0.
- A new figure needs an entry in the manifest, a function in the generator keyed by the same ID, and a figure line in the chapter file.

## Manual Word edits (L-017)

Adi may open a published .docx in Word. Before rebuilding and publishing a chapter, run `uv run python scripts/compare-published.py --verbose` on the current build. To compare by hand:

1. Convert both versions to text and compare them:

   ```
   markitdown "<published .docx>" -o /tmp/published.md
   markitdown "build/<group>/<same name>" -o /tmp/built.md
   diff /tmp/published.md /tmp/built.md
   ```
2. If the published file has changes that are not in the content files, show Adi the diff, port the edits into `content/` or `tables/`, and rebuild.
3. Only publish once the two texts differ only by the intended change.

## Revisions

- A proposal revision triggered by advisor feedback gets a new folder (`new-revision` skill). Smaller changes stay within the current revision and are published with `_lama` archiving.
- Publish the front matter file or the combined document only when Adi asks for it (`--front-matter`, `--combined`).
- Every publish gets an entry in `knowledge/revisions.md`: date, change, page ranges, `_lama` folder, and workspace commit.
- Each revision folder in the Kuliah folder keeps a short `CATATAN_REVISI.md` in Indonesian for Adi: the basis for the revision, the changes, decisions to confirm, and the folder contents. This is the existing convention for that folder.
