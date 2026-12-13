"""Front matter pages: cover, approval pages, and the generated lists.

Layouts follow "Template Proposal Skripsi Software Engineering". Values come from
the front_matter section of config.yaml.
"""
import wx
from paths import CONFIG, TEMPLATE
from wx import esc, ppr, rpr, runs

FM = CONFIG['front_matter']
STUDENT = CONFIG['student']
LOGO = TEMPLATE / 'word' / 'media' / 'image1.png'
TEXT_WIDTH = 8503

PAGE_TITLES = {
    'proposal-approval': 'LEMBAR PERSETUJUAN UJIAN PROPOSAL SKRIPSI',
    'proposal-ratification': 'LEMBAR PENGESAHAN PROPOSAL SKRIPSI',
    'toc': 'DAFTAR ISI',
    'tables': 'DAFTAR TABEL',
    'figures': 'DAFTAR GAMBAR',
}


def line(text, bold=False, italic=False, single=False):
    """A centered paragraph."""
    spacing = '<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>' if single else '<w:spacing w:after="0" w:line="360" w:lineRule="auto"/>'
    return '<w:p>' + ppr(spacing + '<w:jc w:val="center"/>') + runs(text, b=bold, i=italic) + '</w:p>'


def blank(n=1, single=False):
    """n empty paragraphs."""
    return ''.join(line('', single=single) for _ in range(n))


def page_title(text, new_page):
    """A page title in the chapter-title style, optionally starting a new page."""
    brk = '<w:pageBreakBefore/>' if new_page else ''
    return ('<w:p>' + ppr(f'<w:pStyle w:val="JudulBab"/>{brk}<w:spacing w:after="360" w:line="360" w:lineRule="auto"/>')
            + f'<w:r>{rpr()}<w:t>{esc(text)}</w:t></w:r></w:p>')


def signature_table(columns, single=True):
    """A borderless table with one column per signer block; each block is a list of lines."""
    w = TEXT_WIDTH // len(columns)
    none = ''.join(f'<w:{s} w:val="nil"/>' for s in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    cells = ''
    for col in columns:
        paras = ''.join('<w:p>' + ppr(('<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>' if single else '<w:spacing w:after="0"/>'))
                        + runs(t) + '</w:p>' for t in col)
        cells += f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/></w:tcPr>{paras}</w:tc>'
    grid = ''.join(f'<w:gridCol w:w="{w}"/>' for _ in columns)
    return (f'<w:tbl><w:tblPr><w:tblW w:w="{w * len(columns)}" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>{none}</w:tblBorders>'
            f'<w:tblLayout w:type="fixed"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid><w:tr>{cells}</w:tr></w:tbl>')


def signer(heading, people, numbered=False):
    """Lines for one signature block: heading, then a signing space, name, and NIP per person."""
    out = [heading]
    for k, p in enumerate(people, 1):
        prefix = f'{k}. ' if numbered else ''
        out += ['', '', '', prefix + p['name'], ('   ' if numbered else '') + f'NIP. {p["nip"]}']
    return out


def title_block(single=True):
    """Thesis title, author, and NIM, as used on the approval pages."""
    x = ''.join(line(t, bold=True, single=single) for t in FM['title_lines'])
    x += blank(1, single) + line('*Oleh :*', single=single) + line(STUDENT['name'], single=single) + line(f'NIM. {STUDENT["nim"]}', single=single)
    return x


def cover(group):
    """The cover page."""
    label = CONFIG['documents'][group]['cover_label']
    x = line(label, bold=True) + blank(4)
    x += ''.join(line(t, bold=True) for t in FM['title_lines']) + blank(3)
    x += '<w:p>' + ppr('<w:spacing w:after="0" w:line="360" w:lineRule="auto"/><w:jc w:val="center"/>') + wx.IMGRUN(str(LOGO), 4.1, 'Logo Politeknik Negeri Bali') + '</w:p>'
    x += blank(3) + line('Oleh :') + line(STUDENT['name'], bold=True) + line(f'NIM. {STUDENT["nim"]}') + blank(6)
    x += ''.join(line(t, bold=True) for t in FM['institution_lines']) + line(FM['year'], bold=True)
    return x


def institution_statement(first_lines):
    """The statement lines on the approval pages."""
    lines = first_lines + ['di', 'Program Studi Sarjana Terapan', 'Teknologi Rekayasa Perangkat Lunak',
                           'Jurusan Teknologi Informasi - Politeknik Negeri Bali']
    return ''.join(line(t, single=True) for t in lines)


def proposal_approval(new_page):
    """Lembar Persetujuan Ujian Proposal Skripsi."""
    x = page_title(PAGE_TITLES['proposal-approval'], new_page) + title_block() + blank(1, True)
    x += institution_statement(['Proposal Skripsi ini telah Melalui Bimbingan dan Disetujui untuk',
                                'Diseminarkan pada Seminar Proposal Skripsi']) + blank(1, True)
    x += line(f'{FM["place"]}, {FM["year"]}', single=True) + blank(1, True) + line('Disetujui Oleh :', single=True) + blank(1, True)
    a1, a2 = FM['advisors']
    x += signature_table([signer('Dosen Pembimbing 1:', [a1]), signer('Dosen Pembimbing 2:', [a2])])
    return x


def proposal_ratification(new_page):
    """Lembar Pengesahan Proposal Skripsi (completed after the proposal seminar)."""
    x = page_title(PAGE_TITLES['proposal-ratification'], new_page) + title_block() + blank(1, True)
    x += institution_statement(['Proposal Skripsi ini sudah Melalui Seminar Proposal dan Diajukan untuk',
                                'Dilanjutkan sebagai Skripsi']) + blank(1, True)
    x += line(f'{FM["place"]}, {FM["year"]}', single=True) + line('Disetujui Oleh :', single=True) + blank(1, True)
    x += signature_table([signer('Tim Penguji :', FM['examiners'], numbered=True),
                          signer('Dosen Pembimbing :', FM['advisors'], numbered=True)])
    c = FM['coordinator']
    x += blank(1, True) + line('Diketahui Oleh:', single=True)
    x += ''.join(line(t, single=True) for t in c['role_lines']) + blank(3, True)
    x += line(c['name'], single=True) + line(f'NIP. {c["nip"]}', single=True)
    return x


FRONT_PAGES = {'proposal-approval': proposal_approval, 'proposal-ratification': proposal_ratification}


def toc_entry(style, parts, page):
    """One list entry: text parts separated by tabs, then a dot-leader tab and the page."""
    body = '<w:r><w:tab/></w:r>'.join(runs(p) for p in parts)
    return '<w:p>' + ppr(f'<w:pStyle w:val="{style}"/>') + body + '<w:r><w:tab/></w:r>' + runs(str(page)) + '</w:p>'


def caption_entry(caption, page):
    """One entry in Daftar Tabel or Daftar Gambar, with a hanging indent for long captions."""
    return ('<w:p>' + ppr(f'<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{TEXT_WIDTH}"/></w:tabs>'
                          '<w:spacing w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:left="1134" w:hanging="1134"/>')
            + runs(caption.replace('**', '')) + '<w:r><w:tab/></w:r>' + runs(str(page)) + '</w:p>')


def lists(entries, pages, new_page=True):
    """Daftar Isi, Daftar Tabel, and Daftar Gambar.

    entries: list of dicts with kind ('front', 'chapter', 'h2', 'h3', 'end', 'table', 'figure') and text.
    pages: printed page label for each entry, in the same order.
    """
    toc, tables, figures = [], [], []
    for e, pg in zip(entries, pages):
        if e['kind'] in ('front', 'chapter', 'end'):
            toc.append(toc_entry('TOC1', [e['text']], pg))
        elif e['kind'] == 'h2':
            toc.append(toc_entry('TOC2', [e['num'], e['text']], pg))
        elif e['kind'] == 'h3':
            toc.append(toc_entry('TOC3', [e['num'], e['text']], pg))
        elif e['kind'] == 'table':
            tables.append(caption_entry(e['text'], pg))
        elif e['kind'] == 'figure':
            figures.append(caption_entry(e['text'], pg))
    x = page_title(PAGE_TITLES['toc'], new_page) + ''.join(toc)
    x += page_title(PAGE_TITLES['tables'], True) + ''.join(tables)
    x += page_title(PAGE_TITLES['figures'], True) + ''.join(figures)
    return x
