# Chapter content

Each chapter is one Markdown file in this folder. The text is formal Indonesian, exactly as it appears in the document. `builder/content.py` renders every file into a .docx in the campus template. Large tables live as YAML files in `../tables/`.

```
content/
├── proposal/chapter-1.md … chapter-3.md    Proposal Bab I–III
└── thesis/chapter-4.md, chapter-5.md       Skripsi Bab IV–V
```

The format is a small Markdown dialect. Every block maps to exactly one element of the template, so only the constructs below are allowed. Anything else is an error that names the file and line.

## Front matter

```yaml
---
document: proposal        # document group in config.yaml (proposal or thesis)
chapter: III              # chapter number, printed as "BAB III"
title: METODE PENELITIAN  # chapter title in capitals
---
```

## Blocks

Blocks are separated by one blank line.

| Purpose | Syntax |
|---|---|
| Section (H2) | `## 3.1 Objek dan Metode Penelitian` |
| Subsection (H3) | `### 3.1.1 Objek, Lokasi, dan Waktu Penelitian` |
| Lettered heading | `#### a. Lembar Profil Data Sumber` |
| Paragraph | Plain lines, one sentence per line. Lines are joined with single spaces. |
| Keep with next | Add a last line `{keep}` to the paragraph so it stays on the same page as the next block. |
| List item | `- [a.] text` for level 1, `  - [1)] text` for level 2. The label in brackets is printed as written. `- [a.]{keep} text` keeps the item with the next block. |
| Figure | `![Gambar 3.4 Arsitektur Sistem](system-architecture.png){width=13}`. The file is in `figures/output/` and its ID is listed in `figures/manifest.yaml`. The width is in centimetres. The caption is printed under the figure. |
| Inline table | See below |
| Table from YAML | See below |
| Screenshot placeholder | `::: screenshot` block with `caption:` and `shows:` (thesis drafts) |
| Boxed text | `::: box` block. Each line starts with `[left]`, `[center]`, `[right]`, or `[both]`. Optional `{width=8503 font_size=10}`. |
| Note under a table | `::: note` block |
| Blank spacer line | `{{gap}}` |
| Caption without a table or figure | `::: table-caption` or `::: figure-caption` block |

## Inline text markup

| Markup | Result |
|---|---|
| `*kata*` | italic (use for every foreign term) |
| `**kata**` | bold |
| `~x~`, `^x^` | subscript, superscript |
| `«teks»` | yellow-highlighted placeholder for content that does not exist yet |
| `[@zhu2023loghub]` | citation; several keys: `[@he2022survey; @kratzke2022cloudnative]` |

Citations become real Mendeley Cite fields. They are numbered in IEEE order of first appearance, restarting at [1] in each file. Citekeys are defined in `../refs/refs.json` (`citekey` field) and listed in `knowledge/references.md`. Plain `[1]` in the text is printed as ordinary text.

## Tables

Small tables with short cells are written inline:

```markdown
::: table {widths="1850,1650,1600,1803,1600" center="0"}
Tabel 3.4 Kebutuhan Data Penelitian

| Data | Sumber | Teknik | Instrumen | Skala |
|---|---|---|---|---|
| Hasil fungsi sistem | Sistem yang dibangun | Pengujian *black-box* | Lembar kasus uji (Tabel 3.20) | Nominal (lulus/gagal) |
:::
```

Attributes:
- `widths`: column widths in twentieths of a point (dxa); the total for a full-width table is about 9003.
- `center`: zero-based indices of centred columns.
- `font_size`: in points; default 9.
- `blank_line_after=false`: use only when a `::: note` follows the table directly.

Escape a literal `|` in a cell as `\|`.

Tables with long cells, section rows, or symbol images live in `../tables/<document>/table-<chapter>-<n>-<english-slug>.yaml`. The chapter file keeps the caption:

```markdown
::: table {src="tables/proposal/table-3-17-raw-and-staging-layers.yaml"}
Tabel 3.17 Struktur *Layer Raw* dan *Staging*
:::
```

```yaml
columns:
- name: '*Layer*'
  width: 1100
  center: true        # optional
- name: Tabel
  width: 2100
font_size: 9          # optional, default 9
blank_line_after: true  # optional, default true
rows:
- '*Layer*': '*Raw*'
  Tabel: raw_apache
- section: Bagian tabel   # a full-width bold row
- '*Layer*': {symbol: erd-entity}   # a Chapter II symbol image, by ID from figures/manifest.yaml
```

Each row is a mapping from column name to cell text, so a cell can be edited without counting columns. A cell may also be a list of strings, which become separate paragraphs.

## Checking a change

Every build first checks numbering:
- captions must be numbered 1, 2, 3, ... per chapter, with the chapter's own number;
- every "Tabel x.y" or "Gambar x.y" in the text must point to an existing caption.

Run `uv run python scripts/build.py` from `thesis/`. A content error stops the build and names the file and line. `uv run python scripts/compare-published.py --verbose` shows how the build differs from the published documents.
