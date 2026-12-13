# Thesis documents

Builds the proposal (Bab I–III) and the thesis chapters (Bab IV–V) as .docx and .pdf, and publishes them to the Google Drive-synced Kuliah folder.

## Requirements

- Python 3.11 or later and [uv](https://docs.astral.sh/uv/)
- LibreOffice for PDF conversion: `brew install --cask libreoffice`
- Poppler for page checks (`pdftotext`, `pdftoppm`): `brew install poppler`
- MarkItDown for text comparisons: `uv tool install 'markitdown[all]'`
- Chromium for figure rendering: `uv run playwright install chromium`

## Setup

```
cd thesis
uv sync
uv run playwright install chromium
```

## Usage

```
uv run python scripts/build.py                     # build every chapter and chain page numbers
uv run python scripts/build.py --only III          # rebuild one chapter
uv run python scripts/build.py --all               # chapters, separate front matter file, and combined document
uv run python figures/tools/generate-figures.py    # regenerate figures
uv run python scripts/compare-published.py         # compare the build with the published documents
uv run python scripts/publish.py proposal --reason "perbaikan tabel 3.17" --dry-run
uv run python scripts/publish.py proposal --reason "perbaikan tabel 3.17"
```

Outputs go to `build/` (ignored by Git): chapters in `build/<group>/`, the front matter file in `build/<group>/front-matter/`, and the combined document in `build/<group>/combined/`. `publish.py` copies them to the folders named in `config.yaml`. Any file it would replace is first moved into `_lama (<reason> <date>)/`.

## Configuration

`config.yaml` holds:
- `student`: name and NIM used in file names;
- `kuliah_dir`: the Kuliah folder; can be overridden with the `KULIAH_DIR` environment variable;
- `documents`: per document group, the file name pattern, the publish folder, and the chapter source files;
- `build_order` and `first_page`: the order in which page numbers continue across files.

## How a chapter is built

1. A chapter file in `content/` holds the text in a small Markdown dialect (`content/README.md`); long tables come from `tables/`.
2. `builder/content.py` parses it and calls the template engine `builder/wx.py`, which writes WordprocessingML inside the base template in `template/base/`.
   - Citation markers become Mendeley Cite content controls, numbered by first appearance.
   - The bibliography is generated from `refs/refs.json`.
3. `scripts/build.py` converts each .docx to PDF with LibreOffice. It finds the page that starts the bibliography and sets the next chapter's first page.
