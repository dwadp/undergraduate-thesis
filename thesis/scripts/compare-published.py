"""Compares built documents in build/ with the published ones in the Kuliah folder.

Usage:
    python scripts/compare-published.py              # every document group
    python scripts/compare-published.py proposal     # one group
    python scripts/compare-published.py --verbose    # show the first text differences

A chapter passes when the published and built files have the same text, the same
document XML apart from IDs that Word and Mendeley generate at random, the same
citation data, the same embedded images, and the same PDF page count and text.
Exit code 1 means at least one chapter differs; 2 means a file is missing.
"""
import argparse
import base64
import difflib
import hashlib
import json
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'builder'))
from paths import BUILD, CONFIG, KULIAH, document_name  # noqa: E402

CITATION = re.compile(r'MENDELEY_CITATION_v3_([A-Za-z0-9+/=]+)')
RANDOM_ID = re.compile(r'<w:id w:val="-?\d+"/>|w14:(?:paraId|textId)="[^"]*"')


def citations(xml):
    """Returns citation data without the random citation IDs."""
    out = []
    for blob in CITATION.findall(xml):
        data = json.loads(base64.b64decode(blob))
        data.pop('citationID', None)
        out.append(json.dumps(data, sort_keys=True, ensure_ascii=False))
    return out


def normalized_xml(xml):
    """Removes citation payloads and random IDs so that only real content remains."""
    return RANDOM_ID.sub('', CITATION.sub('MENDELEY_CITATION', xml))


def docx_text(path):
    """Converts a .docx to Markdown text with MarkItDown, or to plain text from the XML."""
    if shutil.which('markitdown'):
        return subprocess.run(['markitdown', str(path)], capture_output=True, text=True, check=True).stdout
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8')
    return '\n'.join(re.sub(r'<[^>]+>', '', p) for p in re.findall(r'<w:p[ >].*?</w:p>', xml))


def pdf_info(path):
    """Returns (page count, text) of a PDF, or None when poppler is unavailable."""
    if not path.exists() or not shutil.which('pdftotext'):
        return None
    text = subprocess.run(['pdftotext', '-layout', str(path), '-'], capture_output=True, text=True, check=True).stdout
    return text.count('\f'), text


def compare(published, built, verbose):
    """Returns a list of differences between two .docx files and their PDFs."""
    problems = []
    a, b = zipfile.ZipFile(published), zipfile.ZipFile(built)
    if sorted(a.namelist()) != sorted(b.namelist()):
        problems.append('different parts: ' + ', '.join(sorted(set(a.namelist()) ^ set(b.namelist()))))
    xa, xb = a.read('word/document.xml').decode('utf-8'), b.read('word/document.xml').decode('utf-8')
    if normalized_xml(xa) != normalized_xml(xb):
        problems.append('document.xml content differs')
    if citations(xa) != citations(xb):
        problems.append(f'citation data differs ({len(citations(xa))} published, {len(citations(xb))} built)')
    for name in sorted(set(a.namelist()) & set(b.namelist())):
        if name == 'word/document.xml':
            continue
        if hashlib.sha256(a.read(name)).digest() != hashlib.sha256(b.read(name)).digest():
            problems.append(f'part differs: {name}')
    ta, tb = docx_text(published), docx_text(built)
    if ta != tb:
        problems.append('text differs')
        if verbose:
            diff = difflib.unified_diff(ta.splitlines(), tb.splitlines(), 'published', 'built', lineterm='', n=0)
            problems.extend('    ' + line[:160] for line in list(diff)[:20])
    pa, pb = pdf_info(published.with_suffix('.pdf')), pdf_info(built.with_suffix('.pdf'))
    if pa and pb:
        if pa[0] != pb[0]:
            problems.append(f'PDF pages differ ({pa[0]} published, {pb[0]} built)')
        elif pa[1] != pb[1]:
            problems.append('PDF text differs (same page count)')
    return problems


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('group', nargs='?', choices=sorted(CONFIG['documents']))
    ap.add_argument('--verbose', action='store_true')
    opt = ap.parse_args()

    groups = [opt.group] if opt.group else sorted(CONFIG['documents'])
    status = 0
    for group in groups:
        target = KULIAH / CONFIG['documents'][group]['publish_dir'] / 'Dokumen'
        for ch in CONFIG['documents'][group]['chapters']:
            name = document_name(group, ch['id'])
            published, built = target / name, BUILD / group / name
            if not published.exists() or not built.exists():
                missing = 'published' if not published.exists() else 'built'
                print(f'MISSING  {group} {ch["id"]}: no {missing} file ({name})')
                status = max(status, 2)
                continue
            problems = compare(published, built, opt.verbose)
            print(f'{"SAME" if not problems else "DIFF"}     {group} {ch["id"]}')
            for p in problems:
                print('         ' + p)
            if problems:
                status = max(status, 1)
    sys.exit(status)


if __name__ == '__main__':
    main()
