"""Builds the thesis documents from content/*.md.

Usage:
    python scripts/build.py                  # every chapter as its own .docx + .pdf (supervision mode)
    python scripts/build.py --only III       # one chapter; start page comes from the last full build
    python scripts/build.py --no-pdf         # .docx only (page numbers are not recomputed)
    python scripts/build.py --front-matter   # chapters, then the separate front matter file
    python scripts/build.py --combined       # one document: front matter, all chapters, one bibliography
    python scripts/build.py --all            # chapters, front matter file, and combined document

Every build first checks table and figure numbering and cross-references.
In per-chapter mode, each chapter starts on the page after the previous chapter's body;
the body ends on the page before the one that holds the "DAFTAR PUSTAKA" heading.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'builder'))
import checks  # noqa: E402
from assemble import build_combined, build_front_matter, to_pdf  # noqa: E402
from paths import BUILD, CONFIG, THESIS, document_name  # noqa: E402

RANGES = BUILD / 'page-ranges.json'


def body_pages(pdf):
    """Counts the pages before the page that starts the bibliography."""
    text = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], check=True, capture_output=True, text=True).stdout
    pages = text.split('\f')
    for i, page in enumerate(pages):
        if 'DAFTAR PUSTAKA' in page:
            return i
    return len([p for p in pages if p.strip()])


def run_chapter(group, chapter_id, start):
    """Renders one chapter's Markdown source and returns the generated .docx path."""
    spec = next(c for c in CONFIG['documents'][group]['chapters'] if c['id'] == chapter_id)
    renderer = THESIS / 'builder' / 'content.py'
    result = subprocess.run([sys.executable, str(renderer), str(THESIS / spec['source']), str(start)], cwd=str(THESIS))
    if result.returncode:
        sys.exit(f'Build stopped at chapter {chapter_id}.')
    return BUILD / group / document_name(group, chapter_id)


def build_chapters(only, no_pdf):
    """Builds the chapter files and records their page ranges."""
    saved = json.loads(RANGES.read_text()) if RANGES.exists() else {}
    order = [tuple(x) for x in CONFIG['build_order']]
    if only:
        order = [x for x in order if x[1] == only]
        if not order:
            sys.exit(f'Unknown chapter {only}')

    start = CONFIG['first_page']
    ranges = dict(saved)
    ch = None
    for group, ch in order:
        if only:
            if ch not in saved:
                sys.exit('Run a full build first so the start page is known.')
            start = saved[ch]['start']
        docx = run_chapter(group, ch, start)
        if no_pdf:
            print(f'{ch}: {docx.name} (start {start}, pages not checked)')
            continue
        pdf = to_pdf(docx)
        n = body_pages(pdf)
        ranges[ch] = {'group': group, 'start': start, 'end': start + n - 1, 'docx': docx.name, 'pdf': pdf.name}
        print(f'{ch}: pages {start}-{start + n - 1}  ({pdf.name})')
        start += n

    if not no_pdf:
        if only and ch in saved and ranges[ch]['end'] != saved[ch]['end']:
            print(f'Warning: chapter {ch} now ends on page {ranges[ch]["end"]} instead of {saved[ch]["end"]}. '
                  'Run a full build so the following chapters start on the right page.')
        RANGES.write_text(json.dumps(ranges, indent=2))


def groups_with_front_matter():
    """Document groups that have front pages configured."""
    return [g for g, spec in CONFIG['documents'].items() if spec.get('front_pages')]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--only', help='chapter id to build, for example III')
    ap.add_argument('--no-pdf', action='store_true')
    ap.add_argument('--front-matter', action='store_true', help='also build the separate front matter file')
    ap.add_argument('--combined', action='store_true', help='build the combined single document')
    ap.add_argument('--all', action='store_true', help='chapters, front matter file, and combined document')
    opt = ap.parse_args()

    found = checks.problems()
    if found:
        for p in found:
            print('numbering:', p)
        sys.exit('Fix the numbering problems above, then build again.')

    if opt.combined and not opt.all and not opt.front_matter:
        do_chapters, do_front, do_combined = False, False, True
    else:
        do_chapters, do_front, do_combined = True, opt.front_matter or opt.all, opt.combined or opt.all

    if do_chapters:
        build_chapters(opt.only, opt.no_pdf)
    for group in groups_with_front_matter():
        if do_front:
            out, n = build_front_matter(group)
            print(f'{group} front matter: {n} pages  ({out.name})')
        if do_combined:
            out, n, body_start = build_combined(group)
            print(f'{group} combined: {n} pages, {body_start} front pages  ({out.name})')


if __name__ == '__main__':
    main()
