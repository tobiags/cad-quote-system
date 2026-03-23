from docx import Document
from docx.shared import Pt, RGBColor, Inches, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
import re

MD_PATH  = r"C:\Users\tobid\Downloads\PROJET_CAD_QUOTE\docs\CAD_Quote_System_User_Guide.md"
OUT_PATH = r"C:\Users\tobid\Downloads\PROJET_CAD_QUOTE\docs\CAD_Quote_System_User_Guide.docx"

# ── Colour palette ──────────────────────────────────────────────
C_DARK   = RGBColor(0x1e, 0x29, 0x3b)   # dark navy
C_BLUE   = RGBColor(0x1d, 0x4e, 0xd8)   # blue
C_GRAY   = RGBColor(0x64, 0x74, 0x8b)   # gray
C_WHITE  = RGBColor(0xff, 0xff, 0xff)
C_LIGHT  = RGBColor(0xf1, 0xf5, 0xf9)   # light background
C_GREEN  = RGBColor(0x06, 0x5f, 0x46)
C_AMBER  = RGBColor(0x92, 0x40, 0x0e)

doc = Document()

# ── Page margins ────────────────────────────────────────────────
for section in doc.sections:
    section.top_margin    = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin   = Cm(2.5)
    section.right_margin  = Cm(2.5)

# ── Helper: set cell background ─────────────────────────────────
def set_cell_bg(cell, hex_color):
    tc   = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd  = OxmlElement('w:shd')
    shd.set(qn('w:val'),   'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'),  hex_color)
    tcPr.append(shd)

# ── Helper: add a horizontal rule ───────────────────────────────
def add_hr(doc):
    p   = doc.add_paragraph()
    pPr = p._p.get_or_add_pPr()
    pb  = OxmlElement('w:pBdr')
    bot = OxmlElement('w:bottom')
    bot.set(qn('w:val'),   'single')
    bot.set(qn('w:sz'),    '4')
    bot.set(qn('w:space'), '1')
    bot.set(qn('w:color'), 'CBD5E1')
    pb.append(bot)
    pPr.append(pb)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after  = Pt(6)

# ── Cover page ──────────────────────────────────────────────────
cover = doc.add_paragraph()
cover.alignment = WD_ALIGN_PARAGRAPH.CENTER
cover.paragraph_format.space_before = Pt(60)
r = cover.add_run("CAD Quote System")
r.font.size  = Pt(32)
r.font.bold  = True
r.font.color.rgb = C_DARK

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r2 = sub.add_run("Complete User Guide")
r2.font.size  = Pt(18)
r2.font.color.rgb = C_BLUE

doc.add_paragraph()
meta = doc.add_paragraph()
meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
for line in ["Version 1.0", "March 2026", "https://cad.tobiasagossou.website"]:
    r3 = meta.add_run(line + "\n")
    r3.font.size  = Pt(11)
    r3.font.color.rgb = C_GRAY

doc.add_page_break()

# ── Parse & render markdown ─────────────────────────────────────
with open(MD_PATH, encoding="utf-8") as f:
    lines = f.readlines()

i = 0
in_table    = False
table_rows  = []
in_code     = False
code_lines  = []

def render_inline(run_parent, text):
    """Handle **bold**, `code`, and plain text inline."""
    # Split on bold markers
    parts = re.split(r'(\*\*[^*]+\*\*|`[^`]+`)', text)
    for part in parts:
        if part.startswith('**') and part.endswith('**'):
            r = run_parent.add_run(part[2:-2])
            r.font.bold = True
        elif part.startswith('`') and part.endswith('`'):
            r = run_parent.add_run(part[1:-1])
            r.font.name = 'Courier New'
            r.font.size = Pt(10)
            r.font.color.rgb = C_BLUE
        else:
            if part:
                run_parent.add_run(part)

def flush_table(doc, rows):
    if not rows:
        return
    # First row = header if it contains '---'
    data_rows = [r for r in rows if not all(c.strip().replace('-','').replace('|','') == '' for c in r)]
    if not data_rows:
        return

    cols = max(len(r) for r in data_rows)
    t    = doc.add_table(rows=len(data_rows), cols=cols)
    t.style = 'Table Grid'

    for ri, row in enumerate(data_rows):
        cells = row
        # pad
        while len(cells) < cols:
            cells.append('')
        for ci, cell_text in enumerate(cells[:cols]):
            cell = t.cell(ri, ci)
            cell.text = ''
            p  = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after  = Pt(3)
            render_inline(p, cell_text.strip())
            for run in p.runs:
                run.font.size = Pt(10)
            if ri == 0:
                set_cell_bg(cell, '1E293B')
                for run in p.runs:
                    run.font.bold  = True
                    run.font.color.rgb = C_WHITE
            elif ri % 2 == 0:
                set_cell_bg(cell, 'F8FAFC')

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

def parse_table_row(line):
    line = line.strip().strip('|')
    return [c.strip() for c in line.split('|')]

while i < len(lines):
    line = lines[i].rstrip('\n')

    # ── Code block ──────────────────────────────────────────────
    if line.strip().startswith('```'):
        if not in_code:
            in_code    = True
            code_lines = []
        else:
            in_code = False
            # Render code block
            if code_lines:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent  = Cm(0.5)
                p.paragraph_format.space_before = Pt(4)
                p.paragraph_format.space_after  = Pt(4)
                # background via shading on paragraph
                pPr  = p._p.get_or_add_pPr()
                shd  = OxmlElement('w:shd')
                shd.set(qn('w:val'),   'clear')
                shd.set(qn('w:color'), 'auto')
                shd.set(qn('w:fill'),  'F1F5F9')
                pPr.append(shd)
                code_text = '\n'.join(code_lines)
                r = p.add_run(code_text)
                r.font.name  = 'Courier New'
                r.font.size  = Pt(9)
                r.font.color.rgb = C_DARK
        i += 1
        continue

    if in_code:
        code_lines.append(line)
        i += 1
        continue

    # ── Table ────────────────────────────────────────────────────
    if '|' in line and line.strip().startswith('|'):
        if not in_table:
            in_table   = True
            table_rows = []
        row = parse_table_row(line)
        # Skip separator rows (---)
        if not all(re.match(r'^[-: ]+$', c) for c in row if c):
            table_rows.append(row)
        i += 1
        continue
    else:
        if in_table:
            flush_table(doc, table_rows)
            in_table   = False
            table_rows = []

    stripped = line.strip()

    # ── Skip blank lines ────────────────────────────────────────
    if not stripped:
        i += 1
        continue

    # ── Heading 1 ───────────────────────────────────────────────
    if stripped.startswith('# ') and not stripped.startswith('## '):
        text = stripped[2:].strip()
        p = doc.add_heading(level=1)
        p.clear()
        p.paragraph_format.space_before = Pt(18)
        p.paragraph_format.space_after  = Pt(6)
        r = p.add_run(text)
        r.font.size  = Pt(20)
        r.font.bold  = True
        r.font.color.rgb = C_DARK
        add_hr(doc)
        i += 1
        continue

    # ── Heading 2 ───────────────────────────────────────────────
    if stripped.startswith('## ') and not stripped.startswith('### '):
        text = stripped[3:].strip()
        # Remove anchor links
        text = re.sub(r'\(#[^)]+\)', '', text).strip()
        p = doc.add_heading(level=2)
        p.clear()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after  = Pt(4)
        r = p.add_run(text)
        r.font.size  = Pt(15)
        r.font.bold  = True
        r.font.color.rgb = C_BLUE
        i += 1
        continue

    # ── Heading 3 ───────────────────────────────────────────────
    if stripped.startswith('### '):
        text = stripped[4:].strip()
        p = doc.add_heading(level=3)
        p.clear()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after  = Pt(3)
        r = p.add_run(text)
        r.font.size  = Pt(12)
        r.font.bold  = True
        r.font.color.rgb = C_DARK
        i += 1
        continue

    # ── Heading 4 ───────────────────────────────────────────────
    if stripped.startswith('#### '):
        text = stripped[5:].strip()
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after  = Pt(2)
        r = p.add_run(text)
        r.font.size  = Pt(11)
        r.font.bold  = True
        r.font.color.rgb = C_GRAY
        i += 1
        continue

    # ── Horizontal rule ─────────────────────────────────────────
    if stripped in ('---', '***', '___'):
        add_hr(doc)
        i += 1
        continue

    # ── Blockquote ──────────────────────────────────────────────
    if stripped.startswith('> '):
        text = stripped[2:]
        p = doc.add_paragraph()
        p.paragraph_format.left_indent  = Cm(1.0)
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after  = Pt(3)
        pPr = p._p.get_or_add_pPr()
        shd = OxmlElement('w:shd')
        shd.set(qn('w:val'),   'clear')
        shd.set(qn('w:color'), 'auto')
        shd.set(qn('w:fill'),  'FEF9C3')
        pPr.append(shd)
        render_inline(p, text)
        for r in p.runs:
            r.font.size = Pt(10)
            r.font.color.rgb = C_AMBER
        i += 1
        continue

    # ── Unordered list ──────────────────────────────────────────
    if stripped.startswith('- ') or stripped.startswith('* '):
        text = stripped[2:]
        p = doc.add_paragraph(style='List Bullet')
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after  = Pt(1)
        p.paragraph_format.left_indent  = Cm(0.8)
        render_inline(p, text)
        for r in p.runs:
            r.font.size = Pt(11)
        i += 1
        continue

    # ── Ordered list ────────────────────────────────────────────
    if re.match(r'^\d+\. ', stripped):
        text = re.sub(r'^\d+\. ', '', stripped)
        p = doc.add_paragraph(style='List Number')
        p.paragraph_format.space_before = Pt(1)
        p.paragraph_format.space_after  = Pt(1)
        p.paragraph_format.left_indent  = Cm(0.8)
        render_inline(p, text)
        for r in p.runs:
            r.font.size = Pt(11)
        i += 1
        continue

    # ── Page break ──────────────────────────────────────────────
    if stripped == '---' or 'add_page_break' in stripped:
        doc.add_page_break()
        i += 1
        continue

    # ── Regular paragraph ───────────────────────────────────────
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after  = Pt(6)
    render_inline(p, stripped)
    for r in p.runs:
        r.font.size = Pt(11)
    i += 1

# Flush any remaining table
if in_table:
    flush_table(doc, table_rows)

doc.save(OUT_PATH)
print(f"✅ Word document saved: {OUT_PATH}")
