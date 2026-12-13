"""Finds the pages on which headings, captions, and page titles appear in a built PDF."""
import re
import subprocess
import unicodedata

MARKUP = re.compile(r'\*\*|\*|~|\^')


def norm(text):
    """Normalizes text for matching: removes markup, expands ligatures, collapses spaces."""
    text = unicodedata.normalize('NFKC', MARKUP.sub('', text))
    return re.sub(r'\s+', ' ', text).strip()


def page_texts(pdf):
    """Returns the normalized text of every page of a PDF."""
    raw = subprocess.run(['pdftotext', '-layout', str(pdf), '-'], capture_output=True, text=True, check=True).stdout
    pages = raw.split('\f')
    if pages and not pages[-1].strip():
        pages = pages[:-1]
    return [norm(p) for p in pages]


class PageNotFound(Exception):
    """Raised when a heading, caption, or title cannot be found in the PDF."""


def find(pages, key, start, at_top=False):
    """Returns the index of the first page at or after `start` that contains `key`.

    With at_top, the page must start with the key (used for chapter and page titles,
    so that entries in the table of contents are not mistaken for the real page).
    """
    key = norm(key)
    for i in range(start, len(pages)):
        if (pages[i].startswith(key) if at_top else key in pages[i]):
            return i
    raise PageNotFound(f'not found after page index {start}: {key[:80]}')


def roman(n):
    """Returns n as lowercase Roman numerals."""
    vals = [(1000, 'm'), (900, 'cm'), (500, 'd'), (400, 'cd'), (100, 'c'), (90, 'xc'),
            (50, 'l'), (40, 'xl'), (10, 'x'), (9, 'ix'), (5, 'v'), (4, 'iv'), (1, 'i')]
    out = ''
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out
