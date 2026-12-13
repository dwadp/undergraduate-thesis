"""Small WordprocessingML builder matching the UTS proposal formatting, plus
Mendeley Cite renumbering and bibliography generation."""
import re, json, base64, uuid, random, html, zipfile, os, shutil
from paths import REFS as REFS_PATH, TEMPLATE

REFS = {int(k): v for k, v in json.load(open(REFS_PATH, encoding='utf-8')).items()}
ID2KEY = {v['id']: k for k, v in REFS.items()}

LANG = '<w:lang w:val="id-ID"/>'


def esc(t):
    return html.escape(t, quote=False)


def rpr(b=False, i=False, sub=False, sup=False, sz=None, color=None, hl=False):
    x = ''
    if b: x += '<w:b/><w:bCs/>'
    if i: x += '<w:i/><w:iCs/>'
    if color: x += f'<w:color w:val="{color}"/>'
    if sz: x += f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/>'
    if hl: x += '<w:highlight w:val="yellow"/>'
    if sub: x += '<w:vertAlign w:val="subscript"/>'
    if sup: x += '<w:vertAlign w:val="superscript"/>'
    return '<w:rPr>' + x + LANG + '</w:rPr>'


TOK = re.compile(r'(«[^»]+»|⟦C:[0-9,]+⟧|\*\*.+?\*\*|\*.+?\*|~.+?~|\^.+?\^|\t)')


def runs(s, sz=None, b=False, i=False):
    """markup: **bold**, *italic*, ~sub~, ^sup^, \t tab, ⟦C:1,2⟧ citation marker (UTS numbering)."""
    out = []
    for part in TOK.split(s):
        if not part:
            continue
        if part == '\t':
            out.append('<w:r><w:tab/></w:r>')
        elif part.startswith('⟦'):
            out.append('<w:r>' + (f'<!--sz{sz}-->' if sz else '') + '<w:t>' + part + '</w:t></w:r>')
        elif part.startswith('«'):
            out.extend(_inner(part, sz, b, i, hl=True))
        elif part.startswith('**'):
            out.extend(_inner(part[2:-2], sz, True, i))
        elif part.startswith('*'):
            out.extend(_inner(part[1:-1], sz, b, True))
        elif part.startswith('~'):
            out.append(f'<w:r>{rpr(b, i, sub=True, sz=sz)}<w:t xml:space="preserve">{esc(part[1:-1])}</w:t></w:r>')
        elif part.startswith('^'):
            out.append(f'<w:r>{rpr(b, i, sup=True, sz=sz)}<w:t xml:space="preserve">{esc(part[1:-1])}</w:t></w:r>')
        else:
            out.append(f'<w:r>{rpr(b, i, sz=sz)}<w:t xml:space="preserve">{esc(part)}</w:t></w:r>')
    return ''.join(out)


def _inner(s, sz, b, i, hl=False):
    # allow italic inside bold and vice versa (one level)
    res = []
    for part in re.split(r'(\*[^*]+\*|⟦C:[0-9,]+⟧)', s):
        if not part:
            continue
        if part.startswith('⟦'):
            res.append('<w:r>' + (f'<!--sz{sz}-->' if sz else '') + '<w:t>' + part + '</w:t></w:r>')
        elif part.startswith('*'):
            res.append(f'<w:r>{rpr(b, True, sz=sz, hl=hl)}<w:t xml:space="preserve">{esc(part[1:-1])}</w:t></w:r>')
        else:
            res.append(f'<w:r>{rpr(b, i, sz=sz, hl=hl)}<w:t xml:space="preserve">{esc(part)}</w:t></w:r>')
    return res


def ppr(inner):
    return '<w:pPr>' + inner + '<w:rPr>' + LANG + '</w:rPr></w:pPr>'


def P(s, keep=False):
    k = '<w:keepNext/>' if keep else ''
    return '<w:p>' + ppr(k + '<w:spacing w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:firstLine="709"/><w:jc w:val="both"/>') + runs(s) + '</w:p>'


def PN(s, keep=False, after=0, before=0):
    k = '<w:keepNext/>' if keep else ''
    return '<w:p>' + ppr(k + f'<w:spacing w:before="{before}" w:after="{after}" w:line="360" w:lineRule="auto"/><w:jc w:val="both"/>') + runs(s) + '</w:p>'


def LI(label, s, level=1, keep=False):
    left = 709 if level == 1 else 1134
    k = '<w:keepNext/>' if keep else ''
    return ('<w:p>' + ppr(k + f'<w:tabs><w:tab w:val="left" w:pos="{left}"/></w:tabs><w:spacing w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:left="{left}" w:hanging="425"/><w:jc w:val="both"/>')
            + runs(label) + '<w:r><w:tab/></w:r>' + runs(s) + '</w:p>')


def SUB(label, title):
    """unnumbered-style sub-subheading a. Title (bold), used inside 3.x.x"""
    return ('<w:p>' + ppr('<w:keepNext/><w:tabs><w:tab w:val="left" w:pos="425"/></w:tabs><w:spacing w:before="120" w:after="0" w:line="360" w:lineRule="auto"/><w:ind w:left="425" w:hanging="425"/>')
            + runs(label, b=True) + '<w:r><w:tab/></w:r>' + runs(title, b=True) + '</w:p>')


def BAB(n, title):
    a = ('<w:p>' + ppr('<w:pStyle w:val="JudulBab"/><w:spacing w:after="0" w:line="360" w:lineRule="auto"/>')
         + f'<w:r>{rpr()}<w:t>BAB {n}</w:t></w:r><w:r><w:fldChar w:fldCharType="begin"/><w:instrText xml:space="preserve"> TC "BAB {n} {title}" \\l 1 </w:instrText><w:fldChar w:fldCharType="end"/></w:r></w:p>')
    b = '<w:p>' + ppr('<w:pStyle w:val="JudulBab"/><w:spacing w:after="360" w:line="360" w:lineRule="auto"/>') + f'<w:r>{rpr()}<w:t>{esc(title)}</w:t></w:r></w:p>'
    return a + b


def H2(num, title):
    return ('<w:p>' + ppr('<w:pStyle w:val="Heading2"/><w:keepNext/><w:tabs><w:tab w:val="left" w:pos="567"/></w:tabs><w:spacing w:before="120" w:after="120" w:line="360" w:lineRule="auto"/><w:ind w:left="567" w:hanging="567"/>')
            + f'<w:r>{rpr()}<w:t>{num}</w:t></w:r><w:r><w:tab/></w:r>' + runs(title) + '</w:p>')


def H3(num, title):
    return ('<w:p>' + ppr('<w:pStyle w:val="Heading3"/><w:keepNext/><w:tabs><w:tab w:val="left" w:pos="709"/></w:tabs><w:spacing w:before="120" w:after="120" w:line="360" w:lineRule="auto"/><w:ind w:left="709" w:hanging="709"/>')
            + f'<w:r>{rpr()}<w:t>{num}</w:t></w:r><w:r><w:tab/></w:r>' + runs(title) + '</w:p>')


def CAP_T(s):
    return '<w:p>' + ppr('<w:keepNext/><w:spacing w:before="120" w:after="60"/><w:jc w:val="center"/>') + runs(s, b=True) + '</w:p>'


def CAP_F(s):
    return '<w:p>' + ppr('<w:spacing w:before="60" w:after="120"/><w:jc w:val="center"/>') + runs(s, b=True) + '</w:p>'


def NOTE(s):
    return '<w:p>' + ppr('<w:spacing w:before="60" w:after="120"/><w:jc w:val="both"/>') + runs(s, sz=20) + '</w:p>'


def EQ(markup, num):
    return ('<w:p>' + ppr('<w:tabs><w:tab w:val="center" w:pos="4251"/><w:tab w:val="right" w:pos="8503"/></w:tabs><w:spacing w:before="60" w:after="60" w:line="360" w:lineRule="auto"/>')
            + '<w:r><w:tab/></w:r>' + runs(markup) + '<w:r><w:tab/></w:r>' + f'<w:r>{rpr()}<w:t>({num})</w:t></w:r></w:p>')


def GAP():
    return '<w:p>' + ppr('<w:spacing w:after="0" w:line="240" w:lineRule="auto"/>') + '</w:p>'


B = '<w:top w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:left w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:bottom w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:right w:val="single" w:sz="4" w:space="0" w:color="000000"/>'


def TABLE(widths, header, rows, sz=18, center_cols=(), gap=True):
    tw = sum(widths)
    x = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>%s<w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/><w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/></w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="70" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="70" w:type="dxa"/></w:tblCellMar><w:tblLook w:val="04A0" w:firstRow="1" w:lastRow="0" w:firstColumn="1" w:lastColumn="0" w:noHBand="0" w:noVBand="1"/></w:tblPr>' % (tw, B))
    x += '<w:tblGrid>' + ''.join(f'<w:gridCol w:w="{w}"/>' for w in widths) + '</w:tblGrid>'

    def cell(t, w, head=False, cc=False, span=1):
        sh = '<w:shd w:val="clear" w:color="auto" w:fill="D9D9D9"/>' if head else ''
        gs = f'<w:gridSpan w:val="{span}"/>' if span > 1 else ''
        jc = 'center' if (head or cc) else 'left'
        if isinstance(t, tuple) and t[0] == 'IMG':  # gambar simbol di dalam sel tabel
            ps = '<w:p>' + ppr('<w:spacing w:before="40" w:after="40"/><w:jc w:val="center"/>') + IMGRUN(t[1], t[2], t[3]) + '</w:p>'
            return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{gs}{sh}<w:vAlign w:val="center"/></w:tcPr>{ps}</w:tc>'
        paras = t if isinstance(t, list) else [t]
        ps = ''.join('<w:p>' + ppr(f'<w:spacing w:after="0"/><w:jc w:val="{jc}"/>') + runs(p, sz=sz, b=head) + '</w:p>' for p in paras)
        return f'<w:tc><w:tcPr><w:tcW w:w="{w}" w:type="dxa"/>{gs}{sh}<w:vAlign w:val="{"center" if head else "top"}"/></w:tcPr>{ps}</w:tc>'
    x += '<w:tr><w:trPr><w:cantSplit/><w:tblHeader/><w:jc w:val="center"/></w:trPr>' + ''.join(cell(h, w, head=True) for h, w in zip(header, widths)) + '</w:tr>'
    for r in rows:
        if isinstance(r, dict):
            x += '<w:tr><w:trPr><w:cantSplit/><w:jc w:val="center"/></w:trPr>' + cell('**' + r['section'] + '**', tw, span=len(widths)) + '</w:tr>'
            continue
        x += '<w:tr><w:trPr><w:cantSplit/><w:jc w:val="center"/></w:trPr>' + ''.join(cell(c, w, cc=(k in center_cols)) for k, (c, w) in enumerate(zip(r, widths))) + '</w:tr>'
    return x + '</w:tbl>' + (GAP() if gap else '')  # jarak satu baris setelah tabel


def BOX(paras, width=8503, sz=20):
    x = ('<w:tbl><w:tblPr><w:tblW w:w="%d" w:type="dxa"/><w:jc w:val="center"/><w:tblBorders>%s</w:tblBorders><w:tblLayout w:type="fixed"/><w:tblCellMar><w:top w:w="100" w:type="dxa"/><w:left w:w="160" w:type="dxa"/><w:bottom w:w="100" w:type="dxa"/><w:right w:w="160" w:type="dxa"/></w:tblCellMar></w:tblPr><w:tblGrid><w:gridCol w:w="%d"/></w:tblGrid>' % (width, B, width))
    ps = ''
    for k, (t, jc) in enumerate(paras):
        ps += '<w:p>' + ppr(f'<w:spacing w:after="80" w:line="276" w:lineRule="auto"/><w:jc w:val="{jc}"/>') + runs(t, sz=sz) + '</w:p>'
    return x + f'<w:tr><w:trPr><w:cantSplit/></w:trPr><w:tc><w:tcPr><w:tcW w:w="{width}" w:type="dxa"/></w:tcPr>{ps}</w:tc></w:tr></w:tbl>'


IMGS = []  # (rid, filename, bytes)


def IMGRUN(path, width_cm, name):
    from PIL import Image
    im = Image.open(path)
    w, h = im.size
    cx = int(width_cm * 360000)
    cy = int(cx * h / w)
    n = len(IMGS) + 1
    rid = f'rIdImg{n}'
    fname = f'bab_img{n}.png'
    IMGS.append((rid, fname, open(path, 'rb').read()))
    pid = 100 + n
    return (f'<w:r><w:rPr><w:noProof/></w:rPr><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/><wp:docPr id="{pid}" name="{esc(name)}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/></wp:cNvGraphicFramePr><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:nvPicPr><pic:cNvPr id="{pid}" name="{esc(name)}"/><pic:cNvPicPr><a:picLocks noChangeAspect="1"/></pic:cNvPicPr></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')


def IMG(path, width_cm, name):
    return ('<w:p>' + ppr('<w:keepNext/><w:spacing w:before="120" w:after="0"/><w:jc w:val="center"/>')
            + IMGRUN(path, width_cm, name) + '</w:p>')


# ---------------- Mendeley citations ----------------
CIT_RE = re.compile(r'<w:sdt><w:sdtPr>(?:(?!</w:sdt>).)*?MENDELEY_CITATION_v3_([A-Za-z0-9+/=]+)(?:(?!</w:sdt>).)*?</w:sdt>|<w:r>(?:<!--sz(\d+)-->)?<w:t>⟦C:([0-9,]+)⟧</w:t></w:r>', re.S)
CRPR = '<w:rPr><w:color w:val="000000"/><w:lang w:val="id-ID"/></w:rPr>'


def cite_sdt(keys, numof, old=None, sz=None):
    keys = sorted(set(keys), key=lambda k: numof[k])
    text = ', '.join('[%d]' % numof[k] for k in keys)
    c = old or {"citationID": "MENDELEY_CITATION_" + str(uuid.uuid4()), "properties": {"noteIndex": 0}, "isEdited": False,
                "manualOverride": {"isManuallyOverridden": False, "manualOverrideText": ""}}
    c['manualOverride']['citeprocText'] = text
    c['citationItems'] = [{"id": REFS[k]['id'], "itemData": REFS[k]['itemData'], "isTemporary": False,
                           "suppress-author": False, "composite": False, "author-only": False} for k in keys]
    tag = base64.b64encode(json.dumps(c, ensure_ascii=False, separators=(',', ':')).encode()).decode()
    rp = CRPR if not sz else CRPR.replace('</w:rPr>', f'<w:sz w:val="{sz}"/><w:szCs w:val="{sz}"/></w:rPr>')
    return (f'<w:sdt><w:sdtPr>{rp}<w:tag w:val="MENDELEY_CITATION_v3_{tag}"/><w:id w:val="{random.randint(100000000, 999999999)}"/></w:sdtPr>'
            f'<w:sdtContent><w:r>{rp}<w:t>{text}</w:t></w:r></w:sdtContent></w:sdt>')


def renumber(body):
    order = []
    found = []
    for m in CIT_RE.finditer(body):
        if m.group(1):
            j = json.loads(base64.b64decode(m.group(1)))
            keys = [ID2KEY[ci['id']] for ci in j['citationItems']]
            found.append((m, keys, j, None))
        else:
            keys = [int(x) for x in m.group(3).split(',')]
            found.append((m, keys, None, m.group(2)))
            for k in keys:
                if k not in order:
                    order.append(k)
            continue
        for k in keys:
            if k not in order:
                order.append(k)
    numof = {k: n + 1 for n, k in enumerate(order)}
    out, last = [], 0
    for m, keys, j, sz in found:
        out.append(body[last:m.start()])
        out.append(cite_sdt(keys, numof, j, sz))
        last = m.end()
    out.append(body[last:])
    return ''.join(out), order, len(found)


def bib_runs(s):
    res = []
    for part in re.split(r'(\*[^*]+\*)', s):
        if not part:
            continue
        it = part.startswith('*')
        t = esc(part[1:-1] if it else part)
        r = '<w:rPr>' + ('<w:i/><w:iCs/>' if it else '') + '<w:color w:val="000000"/></w:rPr>'
        res.append(f'<w:r>{r}<w:t xml:space="preserve">{t}</w:t></w:r>')
    return ''.join(res)


def bibliography(order):
    ps = ''
    for n, k in enumerate(order, 1):
        ps += ('<w:p><w:pPr><w:autoSpaceDE w:val="0"/><w:autoSpaceDN w:val="0"/><w:ind w:hanging="640"/><w:rPr><w:color w:val="000000"/></w:rPr></w:pPr>'
               f'<w:r><w:rPr><w:color w:val="000000"/></w:rPr><w:t>[{n}]</w:t><w:tab/></w:r>' + bib_runs(REFS[k]['bib']) + '</w:p>')
    head = ('<w:p>' + ppr('<w:pStyle w:val="JudulBab"/><w:pageBreakBefore/><w:spacing w:after="360" w:line="360" w:lineRule="auto"/>')
            + f'<w:r>{rpr()}<w:t>DAFTAR PUSTAKA</w:t></w:r><w:r><w:fldChar w:fldCharType="begin"/><w:instrText xml:space="preserve"> TC "DAFTAR PUSTAKA" \\l 1 </w:instrText><w:fldChar w:fldCharType="end"/></w:r></w:p>')
    return head + f'<w:sdt><w:sdtPr>{CRPR}<w:tag w:val="MENDELEY_BIBLIOGRAPHY"/><w:id w:val="{random.randint(100000000, 999999999)}"/></w:sdtPr><w:sdtContent>{ps}</w:sdtContent></w:sdt>'


# ---------------- packaging ----------------
BASE = str(TEMPLATE)


def _template_document():
    """Returns the base document.xml and the start and end offsets of its body content."""
    doc = open(BASE + '/word/document.xml', encoding='utf-8').read()
    return doc, doc.index('<w:body>') + 8, doc.index('</w:body>')


def template_sections():
    """Returns the base template's section properties: [cover, front matter, body]."""
    doc, b0, b1 = _template_document()
    return re.findall(r'<w:sectPr\b.*?</w:sectPr>', doc[b0:b1], re.S)


def write_docx(out, body_els, page_start=1, images=()):
    """Writes one chapter file: body, bibliography, and the body section of the template."""
    pre_post, b0, b1 = _template_document()
    sect = re.findall(r'<w:sectPr\b.*?</w:sectPr>', pre_post[b0:b1], re.S)[-1]
    sect = re.sub(r'<w:pgNumType[^>]*/>', f'<w:pgNumType w:start="{page_start}"/>', sect)
    body, order, ncit = renumber(''.join(body_els))
    body += bibliography(order) if order else ''
    _package(out, pre_post[:b0] + body + sect + pre_post[b1:], images)
    return order, ncit


def write_sections(out, sections, images=()):
    """Writes a document made of several sections.

    sections: list of (elements, sectPr, with_citations). Every section except the last
    ends with a paragraph that carries its sectPr; the last sectPr closes the body.
    Citations are numbered across all sections that allow them, and the bibliography
    follows the last such section.
    """
    pre_post, b0, b1 = _template_document()
    parts, order, ncit = [], [], 0
    cited = [i for i, (_, _, c) in enumerate(sections) if c]
    if cited:
        joined = '\x00SECTION\x00'.join(''.join(sections[i][0]) for i in cited)
        renumbered, order, ncit = renumber(joined)
        chunks = dict(zip(cited, renumbered.split('\x00SECTION\x00')))
    for i, (els, sect, _) in enumerate(sections):
        xml = chunks[i] if cited and i in cited else ''.join(els)
        if cited and i == cited[-1] and order:
            xml += bibliography(order)
        if i < len(sections) - 1:
            xml += f'<w:p><w:pPr>{sect}</w:pPr></w:p>'
        else:
            xml += sect
        parts.append(xml)
    _package(out, pre_post[:b0] + ''.join(parts) + pre_post[b1:], images)
    return order, ncit


def _package(out, doc, images):
    """Copies the template package, adds images, and writes document.xml into a .docx."""
    tmp = out + '.dir'
    if os.path.exists(tmp):
        shutil.rmtree(tmp)
    shutil.copytree(BASE, tmp)
    # drop webextension parts (known to slow Mendeley Cite sync)
    shutil.rmtree(tmp + '/word/webextensions', ignore_errors=True)
    rels = open(tmp + '/_rels/.rels', encoding='utf-8').read()
    rels = re.sub(r'<Relationship [^>]*Target="[^"]*(webextension|taskpane)[^"]*"[^>]*/>', '', rels)
    open(tmp + '/_rels/.rels', 'w', encoding='utf-8').write(rels)
    ct = open(tmp + '/[Content_Types].xml', encoding='utf-8').read()
    ct = re.sub(r'<Override [^>]*PartName="/word/webextensions/[^"]*"[^>]*/>', '', ct)
    if 'Extension="png"' not in ct:
        ct = ct.replace('<Default ', '<Default Extension="png" ContentType="image/png"/><Default ', 1)
    open(tmp + '/[Content_Types].xml', 'w', encoding='utf-8').write(ct)
    drels = open(tmp + '/word/_rels/document.xml.rels', encoding='utf-8').read()
    for rid, fname, data in images:
        open(tmp + '/word/media/' + fname, 'wb').write(data)
        drels = drels.replace('</Relationships>', f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{fname}"/></Relationships>')
    open(tmp + '/word/_rels/document.xml.rels', 'w', encoding='utf-8').write(drels)
    open(tmp + '/word/document.xml', 'w', encoding='utf-8').write(doc)
    if os.path.exists(out):
        os.remove(out)
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(tmp + '/[Content_Types].xml', '[Content_Types].xml')
        for root, _, files in os.walk(tmp):
            files = [f for f in files if not (root == tmp and f == '[Content_Types].xml')]
            for f in files:
                p = os.path.join(root, f)
                arc = os.path.relpath(p, tmp)
                z.write(p, arc)
    shutil.rmtree(tmp)
