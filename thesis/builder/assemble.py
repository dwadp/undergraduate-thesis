"""Builds the front matter file (per-chapter mode) and the combined single document.

Per-chapter mode, used during supervision: each chapter is its own file, and the front
matter is a separate file whose lists take page numbers from the chapter PDFs.

Combined mode, used for the final submission: front matter (Roman page numbers), every
chapter (Arabic page numbers from 1), and one bibliography in a single document. Page
numbers in the lists come from the combined PDF itself, so the document is built until
the numbers stop changing.
"""
import json
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import front  # noqa: E402
import wx  # noqa: E402
from content import elements, parse  # noqa: E402
from pages import PageNotFound, find, page_texts, roman  # noqa: E402
from paths import BUILD, CONFIG, THESIS, document_name  # noqa: E402

CHAPTER_START = '<w:p><w:pPr><w:pStyle w:val="JudulBab"/>'


def soffice():
    """Returns the LibreOffice binary on PATH or in the default macOS location."""
    for name in ('soffice', 'libreoffice'):
        found = shutil.which(name)
        if found:
            return found
    mac = Path('/Applications/LibreOffice.app/Contents/MacOS/soffice')
    if mac.exists():
        return str(mac)
    sys.exit('LibreOffice (soffice) not found. Install it with: brew install --cask libreoffice')


def to_pdf(docx):
    """Converts a .docx to .pdf next to it and returns the PDF path."""
    subprocess.run([soffice(), '--headless', '--convert-to', 'pdf', '--outdir', str(docx.parent), str(docx)],
                   check=True, capture_output=True)
    return docx.with_suffix('.pdf')


def group_spec(group):
    """Returns the config of a document group, or exits if it has no front matter configured."""
    spec = CONFIG['documents'][group]
    if not spec.get('front_pages'):
        sys.exit(f'Document group "{group}" has no front_pages in config.yaml yet.')
    return spec


def file_name(group, key):
    """Returns the file name from a pattern such as front_file_pattern."""
    s = CONFIG['student']
    return CONFIG['documents'][group][key].format(nim=s['nim'], name=s['name'])


def front_entries(group):
    """List entries for the front pages themselves (cover first)."""
    out = []
    for page in group_spec(group)['front_pages']:
        title = 'HALAMAN SAMPUL' if page == 'cover' else front.PAGE_TITLES[page]
        out.append({'kind': 'front', 'text': title, 'page': page})
    for key in ('toc', 'tables', 'figures'):
        out.append({'kind': 'front', 'text': front.PAGE_TITLES[key], 'page': key})
    return out


def outline(group):
    """List entries for every chapter: chapter title, headings, and captions, in document order."""
    out = []
    for ch in CONFIG['documents'][group]['chapters']:
        meta, calls = parse(THESIS / ch['source'])
        out.append({'kind': 'chapter', 'text': f'BAB {meta["chapter"]} {meta["title"]}', 'chapter': ch['id']})
        for fn, kw in calls:
            if fn in ('H2', 'H3'):
                out.append({'kind': fn.lower(), 'num': kw['num'], 'text': kw['title'], 'chapter': ch['id']})
            elif fn in ('CAP_T', 'CAP_F'):
                out.append({'kind': 'table' if fn == 'CAP_T' else 'figure', 'text': kw['s'], 'chapter': ch['id']})
    return out


def key_of(e):
    """The text searched for in the PDF for an entry."""
    if e['kind'] in ('h2', 'h3'):
        return f'{e["num"]} {e["text"]}'
    return e['text']


def front_sections(group, entries, labels, new_page_first=False):
    """The cover section and the front matter section, as write_sections expects."""
    sects = wx.template_sections()
    pages = group_spec(group)['front_pages']
    out = []
    if 'cover' in pages:
        out.append(([front.cover(group)], sects[0], False))
    body, first = [], not new_page_first
    for page in pages:
        if page == 'cover':
            continue
        body.append(front.FRONT_PAGES[page](new_page=not first))
        first = False
    body.append(front.lists(entries, labels, new_page=not first))
    out.append((body, sects[1], False))
    return out


def locate_front(texts, entries):
    """Roman page labels for the front entries; the cover is page i."""
    labels, idx = [], 0
    for e in entries:
        if e['kind'] != 'front':
            continue
        if e['page'] != 'cover':
            idx = find(texts, e['text'], idx + 1 if labels else 0, at_top=True)
        labels.append(roman(idx + 1))
    return labels, idx


def locate_body(texts, entries, start_index, number_of):
    """Page labels for chapter, heading, caption, and bibliography entries."""
    labels, idx = [], start_index
    for e in entries:
        if e['kind'] == 'front':
            continue
        at_top = e['kind'] in ('chapter', 'end')
        idx = find(texts, key_of(e), idx, at_top=at_top)
        labels.append(number_of(idx))
    return labels


def build_front_matter(group):
    """Per-chapter mode: writes the front matter file with page numbers from the chapter PDFs."""
    group_spec(group)
    ranges_file = BUILD / 'page-ranges.json'
    if not ranges_file.exists():
        sys.exit('Run a full chapter build first.')
    ranges = json.loads(ranges_file.read_text())
    body_entries = outline(group)
    body_labels = []
    for ch in CONFIG['documents'][group]['chapters']:
        pdf = BUILD / group / document_name(group, ch['id'])
        texts = page_texts(pdf.with_suffix('.pdf'))
        start = ranges[ch['id']]['start']
        mine = [e for e in body_entries if e['chapter'] == ch['id']]
        body_labels += locate_body(texts, mine, 0, lambda i, s=start: str(s + i))
    entries = front_entries(group) + body_entries
    out = BUILD / group / 'front-matter' / file_name(group, 'front_file_pattern')
    out.parent.mkdir(parents=True, exist_ok=True)
    labels = ['0'] * len(front_entries(group)) + body_labels
    for _ in range(3):
        wx.IMGS.clear()
        wx.write_sections(str(out), front_sections(group, entries, labels), images=wx.IMGS)
        texts = page_texts(to_pdf(out))
        front_labels, _ = locate_front(texts, entries)
        new = front_labels + body_labels
        if new == labels:
            return out, len(texts)
        labels = new
    sys.exit('Front matter page numbers did not settle after three builds.')


def build_combined(group):
    """Combined mode: writes one document with front matter, all chapters, and one bibliography."""
    group_spec(group)
    chapters = CONFIG['documents'][group]['chapters']
    entries = front_entries(group) + outline(group) + [{'kind': 'end', 'text': 'DAFTAR PUSTAKA'}]
    out = BUILD / group / 'combined' / file_name(group, 'combined_file_pattern')
    out.parent.mkdir(parents=True, exist_ok=True)
    labels = ['0'] * len(entries)
    for _ in range(4):
        wx.IMGS.clear()
        sections = front_sections(group, entries, labels)
        body = []
        for k, ch in enumerate(chapters):
            _, els = elements(THESIS / ch['source'])
            if k and els and els[0].startswith(CHAPTER_START):
                # Every chapter after the first starts on a new page.
                els[0] = els[0].replace(CHAPTER_START, CHAPTER_START + '<w:pageBreakBefore/>', 1)
            body += els
        sections.append((body, wx.template_sections()[2], True))
        wx.write_sections(str(out), sections, images=wx.IMGS)
        texts = page_texts(to_pdf(out))
        front_labels, last_front = locate_front(texts, entries)
        first = next(e for e in entries if e['kind'] == 'chapter')
        try:
            body_start = find(texts, first['text'], last_front + 1, at_top=True)
        except PageNotFound:
            sys.exit('Could not find the first chapter in the combined PDF.')
        new = front_labels + locate_body(texts, entries, body_start, lambda i: str(i - body_start + 1))
        if new == labels:
            return out, len(texts), body_start
        labels = new
    sys.exit('Combined document page numbers did not settle after four builds.')
