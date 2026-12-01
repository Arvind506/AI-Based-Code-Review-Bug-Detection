"""
doc_helpers.py - Word Document Formatting & Styling Helpers
Replicates the exact styles, fonts, margins, headers, and footers
from sahbaz-dayezy-black-book-refrence-formatting.docx
"""

import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

FONT_NAME = "Times New Roman"
COLOR_PRIMARY_HEX = "0F8C84"      # Teal accent from reference
COLOR_DARK_HEX = "1E293B"         # Dark slate
COLOR_MUTED_HEX = "475569"        # Gray text
COLOR_BG_LIGHT_HEX = "F8FAFC"     # Light background for callouts
COLOR_BORDER_HEX = "CBD5E1"       # Light gray borders

def setup_page_margins(section, top=45, bottom=40, left=63.75, right=63.75):
    section.top_margin = Pt(top)
    section.bottom_margin = Pt(bottom)
    section.left_margin = Pt(left)
    section.right_margin = Pt(right)
    section.page_width = Pt(595.5)    # A4 width
    section.page_height = Pt(842.0)   # A4 height

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=120, bottom=120, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(
        f'<w:tcMar {nsdecls("w")}>'
        f'<w:top w:w="{top}" w:type="dxa"/>'
        f'<w:bottom w:w="{bottom}" w:type="dxa"/>'
        f'<w:left w:w="{left}" w:type="dxa"/>'
        f'<w:right w:w="{right}" w:type="dxa"/>'
        f'</w:tcMar>'
    )
    tcPr.append(tcMar)

def set_table_borders(table, color=COLOR_BORDER_HEX, sz="4", val="single"):
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="none"/>'
        f'<w:right w:val="none"/>'
        f'<w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

def setup_header_footer(section, is_roman=False, start_num=1):
    """Configures running header and dynamic page number footer."""
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False

    # Page number formatting
    sectPr = section._sectPr
    fmt_val = "lowerRoman" if is_roman else "decimal"
    pgNumType = parse_xml(f'<w:pgNumType {nsdecls("w")} w:fmt="{fmt_val}" w:start="{start_num}"/>')
    sectPr.append(pgNumType)

    # Header: 2-column table with project title left, degree right, bottom line
    hdr = section.header
    hdr_p = hdr.paragraphs[0]
    hdr_p.text = ""  # clear default
    
    htbl = hdr.add_table(rows=1, cols=2, width=Inches(6.8))
    htbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_left = htbl.cell(0, 0)
    c_right = htbl.cell(0, 1)

    p_l = c_left.paragraphs[0]
    p_l.paragraph_format.space_before = Pt(0)
    p_l.paragraph_format.space_after = Pt(2)
    r_l = p_l.add_run("AI Code Review & Bug Detection")
    r_l.font.name = FONT_NAME
    r_l.font.size = Pt(8.5)
    r_l.font.bold = True
    r_l.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    p_r = c_right.paragraphs[0]
    p_r.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_r.paragraph_format.space_before = Pt(0)
    p_r.paragraph_format.space_after = Pt(2)
    r_r = p_r.add_run("M.Sc. (Information Technology) | Research Project")
    r_r.font.name = FONT_NAME
    r_r.font.size = Pt(8.5)
    r_r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # Bottom border on header table
    tblPr = htbl._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{COLOR_PRIMARY_HEX}"/>'
        f'<w:top w:val="none"/><w:left w:val="none"/><w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)

    # Footer: centered page number
    ftr = section.footer
    ftr_p = ftr.paragraphs[0]
    ftr_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ftr_p.paragraph_format.space_before = Pt(4)
    ftr_p.paragraph_format.space_after = Pt(0)
    run_f = ftr_p.add_run()
    run_f.font.name = FONT_NAME
    run_f.font.size = Pt(9.5)
    run_f.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    run_f._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w')))
    run_f._r.append(parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w')))
    run_f._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w')))
    run_f._r.append(parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w')))

def add_heading_1(doc, text):
    """Chapter heading: 19pt Bold, Times New Roman, page break before."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(19)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
    return p

def add_heading_2(doc, text):
    """Section heading: 14pt Bold, Times New Roman."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(14)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_heading_3(doc, text):
    """Subsection heading: 13pt Bold, Times New Roman."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(13)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    return p

def add_heading_4(doc, text):
    """Sub-subsection heading: 12pt Bold, Times New Roman."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(12)
    run.font.bold = True
    run.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
    return p

def add_body_p(doc, text, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=6, bold_prefix=None, italic=False):
    """Standard body paragraph with 12pt Times New Roman, 1.2 line spacing."""
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.line_spacing = 1.2
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    
    if bold_prefix:
        r_pre = p.add_run(bold_prefix)
        r_pre.font.name = FONT_NAME
        r_pre.font.size = Pt(12)
        r_pre.font.bold = True
        r_pre.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
        
    run = p.add_run(text)
    run.font.name = FONT_NAME
    run.font.size = Pt(12)
    run.font.italic = italic
    run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_bullet_p(doc, bold_title, text):
    """Bullet list item with bold title prefix."""
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.space_before = Pt(0)
    
    r_b = p.add_run(bold_title)
    r_b.font.name = FONT_NAME
    r_b.font.size = Pt(11.5)
    r_b.font.bold = True
    r_b.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
    
    r_t = p.add_run(" " + text)
    r_t.font.name = FONT_NAME
    r_t.font.size = Pt(11.5)
    r_t.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    return p

def add_callout(doc, text, title="IMPORTANT NOTICE"):
    """Creates a professional callout box with thick left border and light shading."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, COLOR_BG_LIGHT_HEX)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    # Left accent border
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:space="0" w:color="{COLOR_PRIMARY_HEX}"/>'
        f'<w:top w:val="none"/><w:right w:val="none"/><w:bottom w:val="none"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(3)
    r_title = p.add_run(f"📌 {title}: ")
    r_title.font.name = FONT_NAME
    r_title.font.size = Pt(11)
    r_title.font.bold = True
    r_title.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
    
    r_txt = p.add_run(text)
    r_txt.font.name = FONT_NAME
    r_txt.font.size = Pt(11)
    r_txt.font.italic = True
    r_txt.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    
    # Spacing after table
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)

def add_code_block(doc, code_str, filename=""):
    """Adds a dark-themed syntax code box with monospace font and filename header."""
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    set_cell_background(cell, "0F172A")  # Dark slate background
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    
    # Thin border around code block
    tcPr = cell._tc.get_or_add_tcPr()
    borders = parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:bottom w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        f'</w:tcBorders>'
    )
    tcPr.append(borders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.line_spacing = 1.05
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    
    if filename:
        r_f = p.add_run(f"// File: {filename}\n")
        r_f.font.name = "Consolas"
        r_f.font.size = Pt(9.5)
        r_f.font.bold = True
        r_f.font.color.rgb = RGBColor(0x38, 0xBD, 0xF8)  # Cyan
        
    r_c = p.add_run(code_str)
    r_c.font.name = "Consolas"
    r_c.font.size = Pt(9.0)
    r_c.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)  # Light gray
    
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)

def add_styled_table(doc, headers, rows_data, col_widths=None):
    """Creates a beautifully styled academic table with teal header and alternating rows."""
    table = doc.add_table(rows=len(rows_data) + 1, cols=len(headers))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(table)
    
    # Header Row
    hdr_cells = table.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = ""
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        run = p.add_run(title)
        run.font.name = FONT_NAME
        run.font.size = Pt(10)
        run.font.bold = True
        run.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
        set_cell_background(hdr_cells[i], COLOR_PRIMARY_HEX)
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=120, right=120)
        if col_widths and i < len(col_widths):
            hdr_cells[i].width = col_widths[i]
            
    # Data Rows
    for r_idx, row in enumerate(rows_data):
        row_cells = table.rows[r_idx + 1].cells
        bg_color = "F8FAFC" if (r_idx % 2 == 1) else "FFFFFF"
        for c_idx, val in enumerate(row):
            row_cells[c_idx].text = ""
            p = row_cells[c_idx].paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if c_idx > 0 else WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            run = p.add_run(str(val))
            run.font.name = FONT_NAME
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
            set_cell_background(row_cells[c_idx], bg_color)
            set_cell_margins(row_cells[c_idx], top=80, bottom=80, left=100, right=100)
            if col_widths and c_idx < len(col_widths):
                row_cells[c_idx].width = col_widths[c_idx]
                
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(6)
    return table

def add_figure(doc, img_path, caption, width_inches=6.0):
    """Embeds an image with centered alignment and caption."""
    if not os.path.exists(img_path):
        print(f"Warning: image path not found: {img_path}")
        return
        
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(4)
    run = p_img.add_run()
    run.add_picture(img_path, width=Inches(width_inches))
    
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(2)
    p_cap.paragraph_format.space_after = Pt(10)
    run_cap = p_cap.add_run(caption)
    run_cap.font.name = FONT_NAME
    run_cap.font.size = Pt(10)
    run_cap.font.italic = True
    run_cap.font.bold = True
    run_cap.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)
