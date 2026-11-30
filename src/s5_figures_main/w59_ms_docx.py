# -*- coding: utf-8 -*-
"""W59: build the manuscript .docx (MDPI-style) from Manuscript_source.md.
Three-line tables, figures embedded at first citation, superscript author
affiliation markers, hanging-indent references. Mirrors the audited PDF."""
import os, re
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = r"D:\2026-SP"
PKG = os.path.join(ROOT, "ManageFiles", "Submission_package_PYC")
SRC = os.path.join(PKG, "Manuscript_source.md")
FIG = os.path.join(PKG, "Figures")
OUT = os.path.join(PKG, "Manuscript_Agronomy_format.docx")
TNR = "Times New Roman"

def clean(t):
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    return re.sub(r"\*(.+?)\*", r"\1", t).strip()

def base_p(doc, size=10.5, align=WD_ALIGN_PARAGRAPH.JUSTIFY, before=0, after=4,
           line=1.3, style=None):
    p = doc.add_paragraph(style=style)
    pf = p.paragraph_format
    pf.alignment = align
    pf.space_before = Pt(before); pf.space_after = Pt(after)
    pf.line_spacing = line
    return p

def run(p, text, size=10.5, bold=False, italic=False, sup=False):
    r = p.add_run(text)
    r.font.name = TNR; r.font.size = Pt(size)
    r.font.bold = bold; r.font.italic = italic
    r.font.superscript = sup
    r.font.color.rgb = RGBColor(0, 0, 0)
    return r

def heading(doc, text, level):
    p = doc.add_paragraph(style=f"Heading {level}")
    pf = p.paragraph_format
    pf.space_before = Pt(10 if level == 1 else 8); pf.space_after = Pt(4)
    pf.line_spacing = 1.3; pf.keep_with_next = True
    r = p.add_run(text)
    r.font.name = TNR; r.font.size = Pt(12 if level == 1 else 11)
    r.font.bold = True; r.font.italic = (level >= 2)
    r.font.color.rgb = RGBColor(0, 0, 0)
    return p

def set_borders(tbl, edges):
    """edges: dict tag -> sz (eighths of pt); 'none' removes."""
    tblPr = tbl._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None: tblPr.remove(old)
    b = OxmlElement("w:tblBorders")
    for tag in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{tag}")
        sz = edges.get(tag)
        if sz is None:
            el.set(qn("w:val"), "none")
        else:
            el.set(qn("w:val"), "single"); el.set(qn("w:sz"), str(sz))
            el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
        b.append(el)
    tblPr.append(b)

def row_props(row, header=False):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    if header:
        trPr.append(OxmlElement("w:tblHeader"))

def cell_margins(tbl, tw=60):
    tblPr = tbl._tbl.tblPr
    m = OxmlElement("w:tblCellMar")
    for tag in ("top", "left", "bottom", "right"):
        el = OxmlElement(f"w:{tag}"); el.set(qn("w:w"), str(tw)); el.set(qn("w:type"), "dxa")
        m.append(el)
    tblPr.append(m)

NUMERIC = re.compile(r"^[-\u2013\u2014\d.,\s%+=<>n]*$")

def three_line_table(doc, rows):
    ncol = len(rows[0])
    aligns = [1 if all(NUMERIC.match(r[c]) for r in rows[1:]) else 0 for c in range(ncol)]
    tbl = doc.add_table(rows=len(rows), cols=ncol)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    set_borders(tbl, {"top": 12, "bottom": 12})
    cell_margins(tbl)
    # fixed layout + proportional column widths (16 cm text width)
    layout = OxmlElement("w:tblLayout"); layout.set(qn("w:type"), "fixed")
    tbl._tbl.tblPr.append(layout)
    nat = []
    for c in range(ncol):
        wmax = max(len(r[c]) for r in rows)
        minw = max((max((len(w) for w in r[c].split()), default=1)) for r in rows) + 2
        nat.append(max(wmax, minw, 4))
    total_w = 16.0
    widths = [max(n * total_w / sum(nat), 1.1) for n in nat]
    k = total_w / sum(widths)
    widths = [w * k for w in widths]
    tblPr = tbl._tbl.tblPr
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(total_w * 567))); tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    for c in range(ncol):
        tbl.columns[c].width = Cm(widths[c])
        for r in tbl.rows:
            r.cells[c].width = Cm(widths[c])
    for ri, r in enumerate(rows):
        row = tbl.rows[ri]
        row_props(row, header=(ri == 0))
        for ci in range(ncol):
            cell = row.cells[ci]
            cell.text = ""
            p = cell.paragraphs[0]
            pf = p.paragraph_format
            pf.space_before = Pt(1); pf.space_after = Pt(1); pf.line_spacing = 1.15
            pf.alignment = (WD_ALIGN_PARAGRAPH.CENTER if aligns[c]
                            else WD_ALIGN_PARAGRAPH.LEFT)
            run(p, r[ci], size=8.5, bold=(ri == 0))
            if ri == 0:  # light rule under the header row
                tcPr = cell._tc.get_or_add_tcPr()
                b = OxmlElement("w:tcBorders")
                el = OxmlElement("w:bottom")
                el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "6")
                el.set(qn("w:space"), "0"); el.set(qn("w:color"), "000000")
                b.append(el); tcPr.append(b)
    return tbl

SEP = re.compile(r"^[-: ]+$")

def read_table(lines, j):
    rows = []
    while j < len(lines):
        t = lines[j].strip()
        if not t.startswith("|"):
            if not rows and not t: j += 1; continue
            break
        cells = [c.strip() for c in t.strip("|").split("|")]
        if not all(SEP.match(c) for c in cells):
            rows.append([clean(c) for c in cells])
        j += 1
    return rows, j

def add_caption(doc, label, text, size=9):
    p = base_p(doc, size=size, align=WD_ALIGN_PARAGRAPH.LEFT, before=2, after=4, line=1.25)
    p.paragraph_format.keep_with_next = True
    run(p, label + " ", size=size, bold=True)
    run(p, text, size=size)
    return p

def add_figure(doc, n, caption):
    path = os.path.join(FIG, f"Figure{n}_*.png")
    import glob
    g = glob.glob(path)
    if not g: return
    p = base_p(doc, align=WD_ALIGN_PARAGRAPH.CENTER, before=6, after=2, line=1.0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(g[0], width=Cm(16.0))
    add_caption(doc, f"Figure {n}.", caption)

md = open(SRC, encoding="utf-8").read()
body_md, tail_md = md.split("## Figure Captions")[0], md[md.find("## Figure Captions"):]
caps = {int(m.group(1)): clean(m.group(2)) for m in
        re.finditer(r"\*\*Figure (\d+)\.\*\* (.*?)(?=\n\n|\Z)",
                    tail_md.split("## References")[0], flags=re.S)}

doc = Document()
# page + base style
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
sec.top_margin = sec.bottom_margin = Cm(2.54)
sec.left_margin = sec.right_margin = Cm(2.5)
st = doc.styles["Normal"]
st.font.name = TNR; st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), TNR)
# footer: draft note + page number
fp = sec.footer.paragraphs[0]
fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
fr = fp.add_run("Agronomy submission draft  |  page ")
fr.font.name = TNR; fr.font.size = Pt(8.5); fr.font.italic = True
fld = OxmlElement("w:fldSimple"); fld.set(qn("w:instr"), "PAGE \\* arabic")
fp._p.append(fld)

lines = body_md.split("\n")
placed = set()
i = 0
skip_front = True
while i < len(lines):
    s = lines[i].rstrip()
    if skip_front:                          # ---- front matter: title .. keywords ----
        if not s.strip() or s.strip() == "---":
            i += 1; continue
        if s.startswith("# "):              # title
            p = base_p(doc, align=WD_ALIGN_PARAGRAPH.LEFT, after=8, line=1.2)
            run(p, clean(s[2:]), size=17, bold=True)
        elif s.startswith("**Yucheng Peng"):  # author line -> runs with superscripts
            p = base_p(doc, align=WD_ALIGN_PARAGRAPH.LEFT, after=6, line=1.25)
            names = clean(s).replace(" and ", ", ").split(", ")
            names = [n for n in names if n]
            for k, entry in enumerate(names):
                m = re.match(r"^(.*?)\s+(\d)\s*,?\s*(\*?)$", entry)
                if m is None:
                    run(p, entry, size=12); continue
                nm, num, star = m.group(1), m.group(2), m.group(3)
                run(p, nm, size=12)
                run(p, num, size=12, sup=True)
                if star: run(p, ",*", size=12)
                if k < len(names) - 1: run(p, ", ", size=12)
        elif re.match(r"^\d\s", s) or s.startswith("Correspond"):
            p = base_p(doc, align=WD_ALIGN_PARAGRAPH.LEFT, after=2, line=1.2)
            run(p, clean(s), size=9.5)
        elif s.startswith("## Abstract"):
            p = base_p(doc, align=WD_ALIGN_PARAGRAPH.LEFT, before=8, after=2, line=1.3)
            run(p, "Abstract: ", size=10, bold=True)
            absm = re.search(r"## Abstract\n\n(.*?)(?=\n\n\*\*Keywords)", "\n".join(lines[i:]), flags=re.S).group(1)
            run(p, " ".join(clean(absm).split()), size=10)
            i += len(absm.split("\n"))          # skip abstract body lines
        elif s.startswith("**Keywords"):
            p = base_p(doc, align=WD_ALIGN_PARAGRAPH.LEFT, after=6, line=1.3)
            run(p, "Keywords: ", size=10, bold=True)
            run(p, clean(s.replace("**Keywords:**", "")), size=10)
            skip_front = False
        i += 1; continue
    # ---- main body ----
    if not s.strip() or s.strip() == "---": i += 1; continue
    if s.startswith("**Table"):                 # caption + table stay together
        cap = clean(s)
        rows, j = read_table(lines, i + 1)
        add_caption(doc, cap.split(".")[0] + ".", cap.split(".", 1)[1].strip() if "." in cap else cap)
        if rows: three_line_table(doc, rows)
        base_p(doc, after=4, line=1.0)
        i = j; continue
    if s.startswith("|"):
        rows, j = read_table(lines, i)
        three_line_table(doc, rows)
        base_p(doc, after=4, line=1.0)
        i = j; continue
    if s.startswith("### "): heading(doc, clean(s[4:]), 2)
    elif s.startswith("## "): heading(doc, clean(s[3:]), 1)
    elif s.startswith("**Keywords"): pass
    else:
        p = base_p(doc)
        run(p, clean(s), size=10.5)
    t = clean(s)
    for n in sorted(caps):
        if n in placed: continue
        if re.search(rf"Figure {n}\b", t):
            add_figure(doc, n, caps[n]); placed.add(n)
    i += 1
for n in sorted(caps):
    if n not in placed: add_figure(doc, n, caps[n]); placed.add(n)

# ---- back matter: Table 5 + references (Figure Captions are consumed inline) ----
back = tail_md.split("## References")[0].split("\n")
i = 0
while i < len(back):
    s = back[i].rstrip()
    if s.startswith("**Table"):
        cap = clean(s)
        rows, j = read_table(back, i + 1)
        add_caption(doc, cap.split(".")[0] + ".", cap.split(".", 1)[1].strip() if "." in cap else cap)
        if rows: three_line_table(doc, rows)
        base_p(doc, after=4, line=1.0)
        i = j; continue
    i += 1

refs = md[md.find("## References"):]
ref_lines = refs.split("\n")
for s in ref_lines:
    s = s.rstrip()
    if not s.strip() or s.strip() == "---": continue
    if s.startswith("## "):
        heading(doc, clean(s[3:]), 1)
    elif re.match(r"^\d+\.\s", s):
        p = base_p(doc, size=9.5, align=WD_ALIGN_PARAGRAPH.LEFT, after=3, line=1.25)
        pf = p.paragraph_format
        pf.left_indent = Cm(1.0); pf.first_line_indent = Cm(-1.0)
        run(p, clean(s), size=9.5)

doc.save(OUT)
import glob as _g
print("saved:", OUT, "|", round(os.path.getsize(OUT) / 1e6, 2), "MB | figures:",
      len(_g.glob(os.path.join(FIG, "Figure*.png"))), "in fig dir")
