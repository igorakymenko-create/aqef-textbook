#!/usr/bin/env python3
"""Build the AQEF Textbook (.docx, then .pdf) from the Markdown source in ../src.

Usage:  python3 build/build.py OUTPUT_NAME        (writes OUTPUT_NAME.docx and OUTPUT_NAME.pdf)

Requires: python-docx, pymupdf; LibreOffice (soffice); the font Carlito, which has the
metrics of Calibri, the font named in the .docx.

Files are joined in name order. The Markdown used is small:
  # chapter or appendix (new page, in Contents)      ## section      ### subsection
  > quotation      - bullet      1. numbered item      | table |      ![](figures/x.png){width in pt}
  % subtitle line      **bold**  *italic*  `code`
In 00-front-matter.md every ## starts a new page; Contents follows it.
"""
import glob, os, re, subprocess, sys, tempfile
import docx, pymupdf
from docx.enum.text import WD_ALIGN_PARAGRAPH as AL, WD_TAB_ALIGNMENT as TA, WD_TAB_LEADER as TL
from docx.oxml import OxmlElement as OE
from docx.oxml.ns import qn
from docx.shared import Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, '..', 'src')
NAVY, BODY, BLUE = RGBColor(0x18, 0x39, 0x53), RGBColor(0x19, 0x22, 0x2C), '4F81BD'
EDITION, DATE = [x.strip() for x in open(os.path.join(SRC, 'edition.txt'), encoding='utf-8').read().split('·')]
FONT = 'Calibri'
INLINE = re.compile(r'(\*\*.+?\*\*|\*[^*\s][^*]*?\*|`[^`]+`)')


def el(tag, **a):
    e = OE(tag)
    for k, v in a.items():
        e.set(qn('w:' + k), str(v))
    return e


def style(d, name, size, bold=None, italic=None, color=BODY, before=0, after=0, line=1.15, keep=False, base=None):
    st = d.styles[name] if name in [s.name for s in d.styles] else d.styles.add_style(name, 1)
    if base:
        st.base_style = d.styles[base]
    f = st.font; f.name = FONT; f.size = Pt(size); f.bold = bold; f.italic = italic; f.color.rgb = color
    rf = st.element.get_or_add_rPr().get_or_add_rFonts()
    for k in list(rf.attrib):
        if 'Theme' in k:
            del rf.attrib[k]
    for k in ('ascii', 'hAnsi', 'cs', 'eastAsia'):
        rf.set(qn('w:' + k), FONT)
    p = st.paragraph_format
    p.space_before, p.space_after, p.line_spacing, p.keep_with_next = Pt(before), Pt(after), line, keep
    p.widow_control = True
    return st


def runs(p, text, italic=None, bold=None, size=None):
    for part in INLINE.split(text):
        if not part:
            continue
        b, i, code = bold, italic, False
        while True:
            if part.startswith('**') and part.endswith('**') and len(part) > 4:
                b, part = True, part[2:-2]
                if '`' in part or re.search(r'(?<!\*)\*[^*]+\*', part):
                    runs(p, part, i, True, size); part = ''
                    break
            elif part[0] == '*' and part[-1] == '*' and len(part) > 2:
                i, part = True, part[1:-1]
                if '`' in part:
                    runs(p, part, True, b, size); part = ''
                    break
            elif part[0] == '`' and part[-1] == '`' and len(part) > 2:
                code, part = True, part[1:-1]
                break
            else:
                break
        if not part:
            continue
        r = p.add_run(part); r.bold = b; r.italic = i
        if size:
            r.font.size = Pt(size)
        if code:
            r.font.name = 'Consolas'; r.font.size = Pt((size or 11) - 1)
            r._r.rPr.rFonts.set(qn('w:cs'), 'Consolas')


def field(p, instr, size=None):
    for kind, txt in (('begin', None), (None, instr), ('separate', None), ('t', '1'), ('end', None)):
        r = p.add_run()
        if size:
            r.font.size = Pt(size)
        if kind in ('begin', 'separate', 'end'):
            r._r.append(el('w:fldChar', fldCharType=kind))
        elif kind == 't':
            r.text = txt
        else:
            t = el('w:instrText'); t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve'); t.text = txt; r._r.append(t)


def table(d, lines):
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in lines if not re.match(r'^\|[-| ]+\|$', l)]
    n = len(rows[0]); W = 488
    size = [max(14, min(60, max(len(r[k]) for r in rows))) for k in range(n)]
    w = [W * s / sum(size) for s in size]
    least = [max(len(x) for r in rows for x in re.split(r'[\s]', r[k])) * 5.7 + 13 for k in range(n)]
    for _ in range(3):
        short = [k for k in range(n) if w[k] < least[k]]
        if not short:
            break
        rest = W - sum(least[k] for k in short); free = sum(w[k] for k in range(n) if k not in short)
        w = [least[k] if k in short else w[k] * rest / free for k in range(n)]
    t = d.add_table(rows=0, cols=n); t.autofit = False
    pr = t._tbl.tblPr
    b = el('w:tblBorders')
    for side in ('top', 'bottom', 'insideH'):
        b.append(el('w:' + side, val='single', sz=4, space=0, color='A9BFD6'))
    nxt = next((x for x in pr if x.tag in (qn('w:shd'), qn('w:tblLayout'), qn('w:tblCellMar'), qn('w:tblLook'))), None)
    pr.append(b) if nxt is None else nxt.addprevious(b)
    for g, x in zip(t._tbl.tblGrid.findall(qn('w:gridCol')), w):
        g.set(qn('w:w'), str(int(x * 20)))
    for ri, r in enumerate(rows):
        row = t.add_row(); trp = row._tr.get_or_add_trPr(); trp.append(el('w:cantSplit'))
        if ri == 0:
            trp.append(el('w:tblHeader'))
        for k in range(n):
            c = row.cells[k]; c.width = Pt(w[k])
            if ri % 2 == 0:
                c._tc.get_or_add_tcPr().append(el('w:shd', val='clear', color='auto', fill='D3DFEE' if ri == 0 else 'EEF3F9'))
            p = c.paragraphs[0]; p.style = d.styles['Table Text']
            p.paragraph_format.keep_with_next = ri < len(rows) - 1 and len(rows) < 9
            runs(p, r[k], bold=True if ri == 0 else None)
    sp = d.add_paragraph(); sp.paragraph_format.space_after = Pt(4); sp.paragraph_format.line_spacing = 0.7


def make(pages, out):
    d = docx.Document()
    s = d.sections[0]; s.page_width, s.page_height = Pt(612), Pt(792)
    s.left_margin = s.right_margin = Pt(62); s.top_margin = Pt(56); s.bottom_margin = Pt(62); s.footer_distance = Pt(34)
    style(d, 'Normal', 11, after=9)
    style(d, 'Heading 1', 20, True, color=NAVY, after=14, keep=True, line=1.0)
    style(d, 'Heading 2', 14, True, color=NAVY, before=16, after=3, keep=True, line=1.0)
    style(d, 'Heading 3', 12, True, color=NAVY, before=7, after=2, keep=True, line=1.0)
    q = style(d, 'Quotation', 11, italic=True, before=2, after=11, base='Normal')
    q.paragraph_format.left_indent = Pt(20); q.paragraph_format.right_indent = Pt(14)
    c = style(d, 'Figure Caption', 11, italic=True, after=12, base='Normal'); c.paragraph_format.alignment = AL.CENTER
    n = style(d, 'Numbered Item', 11, after=5, base='Normal')
    n.paragraph_format.left_indent = Pt(26); n.paragraph_format.first_line_indent = Pt(-20)
    n.paragraph_format.tab_stops.add_tab_stop(Pt(26))
    b = style(d, 'List Bullet', 11, after=4); b.paragraph_format.left_indent = Pt(26); b.paragraph_format.first_line_indent = Pt(-14)
    style(d, 'Table Text', 10, before=1.5, after=1.5, line=1.05, base='Normal')
    tc = style(d, 'TOC 1', 11, after=5, line=1.1); tc.paragraph_format.tab_stops.add_tab_stop(Pt(488), TA.RIGHT, TL.DOTS)
    bd = el('w:pBdr'); bd.append(el('w:bottom', val='single', sz=8, space=4, color=BLUE))
    ppr = d.styles['Heading 1'].element.get_or_add_pPr()
    anchor = ppr.find(qn('w:spacing')); anchor.addprevious(bd)
    f = s.footer.paragraphs[0]; f.alignment = AL.CENTER
    r = f.add_run(f'AQEF TEXTBOOK · {EDITION.upper()} · {DATE.upper()} · '); r.font.size = Pt(8)
    field(f, 'PAGE', 8)
    z = d.settings.element.find(qn('w:zoom'))
    if z is not None:
        z.set(qn('w:percent'), '100')
    cp = d.core_properties
    cp.title, cp.author, cp.subject, cp.comments = f'AQEF Textbook — AI Quality Engineering, {EDITION}', 'Igor Akymenko', 'AI Quality Engineering', ''

    heads = []
    def contents():
        h = d.add_paragraph(style='Heading 1'); h.add_run('Contents'); h.paragraph_format.page_break_before = True
        pr = h._p.get_or_add_pPr(); pr.append(el('w:outlineLvl', val=9))
        first = True; entries = all_heads()
        for k, t in enumerate(entries):
            p = d.add_paragraph(style='TOC 1')
            if first:
                for kind, txt in (('begin', None), (None, r' TOC \o "1-1" \h \z \u '), ('separate', None)):
                    r = p.add_run()
                    if kind:
                        r._r.append(el('w:fldChar', fldCharType=kind))
                    else:
                        i = el('w:instrText'); i.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve'); i.text = txt; r._r.append(i)
                first = False
            link = el('w:hyperlink', anchor=f'_Toc{k + 1:04d}', history=1); p._p.append(link)
            for txt in (t, '\t', str(pages.get(t, '0'))):
                r = p.add_run(txt); link.append(r._r)
            if k == len(entries) - 1:
                p.add_run()._r.append(el('w:fldChar', fldCharType='end'))

    files = sorted(glob.glob(os.path.join(SRC, '*.md')))
    def all_heads():
        return [m for fn in files[1:] for m in re.findall(r'^# (.+)$', open(fn, encoding='utf-8').read(), re.M)]
    for fi, fn in enumerate(files):
        if fi == 1:
            contents()
        blocks = [x for x in re.split(r'\n\s*\n', open(fn, encoding='utf-8').read().strip())]
        nfront = 0; prev = ''
        for bi, bl in enumerate(blocks):
            bl = bl.strip()
            if bl.startswith('|'):
                table(d, bl.splitlines()); prev = 'T'; continue
            m = re.match(r'(#{1,3}) (.*)', bl)
            if m:
                lv = len(m[1])
                p = d.add_paragraph(style=f'Heading {lv}'); r = p.add_run(m[2])
                if lv == 1 and fi:
                    p.paragraph_format.page_break_before = True
                    heads.append(m[2]); k = len(heads)
                    p._p.insert(p._p.index(r._r), el('w:bookmarkStart', id=k, name=f'_Toc{k:04d}')); p._p.append(el('w:bookmarkEnd', id=k))
                if lv == 1 and not fi:
                    p._p.get_or_add_pPr().append(el('w:outlineLvl', val=9))
                if fi == 0 and lv == 2:
                    nfront += 1
                    if nfront > 1:
                        p.paragraph_format.page_break_before = True
                prev = 'H'; continue
            m = re.match(r'!\[(.*?)\]\((.+?)\)\{(\d+)\}', bl)
            if m:
                p = d.add_paragraph(); p.alignment = AL.CENTER; p.paragraph_format.keep_with_next = True
                p.paragraph_format.space_before = Pt(6); p.paragraph_format.space_after = Pt(6)
                p.add_run().add_picture(os.path.join(SRC, m[2]), width=Pt(min(488, int(m[3]))))
                doc = p._p.find('.//' + qn('wp:docPr'))
                nxt = blocks[bi + 1] if bi + 1 < len(blocks) else ''      # the caption serves as alternative text
                if doc is not None:
                    doc.set('descr', m[1] or (re.sub(r'[*`]', '', nxt)[:250] if 'Figure' in nxt[:12] else 'Diagram'))
                prev = 'I'; continue
            if bl.startswith('% '):
                p = d.add_paragraph(); r = p.add_run(bl[2:]); r.italic = True; r.font.size = Pt(15); r.font.color.rgb = RGBColor(0x4F, 0x81, 0xBD)
                p.paragraph_format.space_after = Pt(14); continue
            bl = re.sub(r'\s*\n\s*(?!- )', ' ', bl)
            if bl.startswith('> '):
                runs(d.add_paragraph(style='Quotation'), bl[2:].replace(' > ', ' ')); continue
            if bl.startswith('- '):
                for x in re.split(r'\n- |^- ', bl):
                    if x:
                        runs(d.add_paragraph(style='List Bullet'), x)
                continue
            m = re.match(r'(\d+)\. (.*)', bl)
            if m:
                p = d.add_paragraph(style='Numbered Item'); p.add_run(m[1] + '.\t'); runs(p, m[2]); continue
            cap = bl.lstrip('*').startswith('Figure ') and prev == 'I'
            p = d.add_paragraph(style='Figure Caption' if cap and len(bl) < 110 else 'Normal')
            runs(p, bl); prev = 'P'
    d.save(out)
    return heads


def main():
    name = sys.argv[1]; pages = {}
    for _ in range(3):
        heads = make(pages, name + '.docx')
        subprocess.run(['soffice', '--headless', '--convert-to', 'pdf', '--outdir', os.path.dirname(os.path.abspath(name)), name + '.docx'],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        d = pymupdf.open(name + '.pdf'); new = {}; n = 0
        norm = lambda t: re.sub(r'\W', '', t)
        for i, p in enumerate(d):
            top = norm(''.join(s['text'] for b in p.get_text('dict')['blocks'] for l in b.get('lines', []) for s in l['spans'] if s['size'] > 19))
            if n < len(heads) and top == norm(heads[n]):
                new[heads[n]] = i + 1; n += 1
        d.close()
        if n != len(heads):
            raise SystemExit(f'heading not found: {heads[n]}')
        if new == pages:
            break
        pages = new
    print(name + '.docx', name + '.pdf')


if __name__ == '__main__':
    main()
