"""
build_documentation_docx.py - Master Orchestrator for Generating Word Documentation (.docx)
Builds the complete master project documentation in Word (.docx) inside Project_Documentation folder.
Strictly mirrors the formatting, styles, topics, and layout of sahbaz-dayezy-black-book-refrence-formatting.docx
and populates it with the rich content from Arvind(AI_Code_Review_Bug_Detection) - reference for content.pdf.
"""

import os
import sys
import docx
from doc_helpers import (
    setup_page_margins, setup_header_footer, FONT_NAME
)
from doc_preliminary import (
    build_cover_page, build_certificate_page, build_declaration_page, build_abstract_and_ack, build_toc_and_lists
)
from doc_chapters_1_4 import build_chapters_1_to_4
from doc_chapters_5_8 import build_chapters_5_to_8

def main():
    print("=" * 75)
    print("STARTING MASTER DOCX DOCUMENTATION GENERATION PIPELINE")
    print("=" * 75)

    base_dir = r"d:\AI-Code-Review-Bug-Detection-Assistant-main"
    proj_doc_dir = os.path.join(base_dir, "Project_Documentation")
    assets_dir = os.path.join(base_dir, "report_assets")
    logo_path = os.path.join(assets_dir, "spdt_college_logo_clean.png")
    
    if not os.path.exists(logo_path):
        logo_path = os.path.join(proj_doc_dir, "extracted_images", "image_00.png")
    print(f"College Logo Path: {logo_path} (exists: {os.path.exists(logo_path)})")
    print(f"Assets Directory: {assets_dir} (exists: {os.path.exists(assets_dir)})")

    target_docx_path = os.path.join(proj_doc_dir, "Arvind_Kushwaha_AI_Code_Review_Bug_Detection_Documentation.docx")
    print(f"Target Output: {target_docx_path}")

    # 1. Initialize Document
    doc = docx.Document()

    # 2. Configure Default Styles to Times New Roman
    style_normal = doc.styles['Normal']
    style_normal.font.name = FONT_NAME
    style_normal.font.size = docx.shared.Pt(12)
    style_normal.paragraph_format.line_spacing = 1.2
    style_normal.paragraph_format.space_after = docx.shared.Pt(6)

    # 3. Build Preliminary Section
    print("[1/4] Compiling Cover Page, Certificate & Declaration (Section 0)...")
    build_cover_page(doc, logo_path)
    build_certificate_page(doc, logo_path)
    build_declaration_page(doc)

    print("[2/4] Compiling Abstract, Acknowledgement, Table of Contents & Lists (Section 1 - Roman Numerals)...")
    build_abstract_and_ack(doc)
    build_toc_and_lists(doc)

    # 4. Add Section for Chapters (Arabic Numerals starting at Page 1)
    print("[3/4] Compiling Chapters 1 through 4 (Introduction, Literature, Requirements, Design)...")
    sec_chapters = doc.add_section()
    setup_page_margins(sec_chapters, top=45, bottom=40, left=63.75, right=63.75)
    setup_header_footer(sec_chapters, is_roman=False, start_num=1)

    build_chapters_1_to_4(doc, assets_dir)

    print("[4/4] Compiling Chapters 5 through 8, References & Appendices (Implementation, Testing, Results, Conclusion)...")
    build_chapters_5_to_8(doc, assets_dir)

    # 5. Save Document
    doc.save(target_docx_path)
    file_size_mb = os.path.getsize(target_docx_path) / (1024 * 1024)
    print(f"Successfully generated DOCX: {target_docx_path}")
    print(f"File Size: {file_size_mb:.2f} MB")

    # 6. Verify Page Count via Microsoft Word COM
    print("=" * 75)
    print("VERIFYING PAGE COUNT VIA MICROSOFT WORD COM ENGINE...")
    print("=" * 75)
    try:
        import subprocess
        ps_cmd = f"""
        $word = $null
        try {{
            $word = New-Object -ComObject Word.Application
            $word.Visible = $false
            $doc = $word.Documents.Open("{target_docx_path}")
            $doc.Repaginate()
            $pages = $doc.ComputeStatistics(2)
            Write-Output "PAGE_COUNT: $pages"
            $doc.Close([ref]$false)
        }} finally {{
            if ($word) {{
                $word.Quit()
                [System.Runtime.InteropServices.Marshal]::ReleaseComObject($word) | Out-Null
            }}
        }}
        """
        proc = subprocess.run(["powershell", "-NoProfile", "-Command", ps_cmd], capture_output=True, text=True, timeout=60)
        output = proc.stdout.strip()
        print(f"Word Engine Output:\n{output}")
        for line in output.split("\n"):
            if "PAGE_COUNT:" in line:
                page_count = int(line.split(":")[1].strip())
                print(f"VERIFIED TOTAL PAGE COUNT IN WORD: {page_count} PAGES")
                if page_count >= 55:
                    print(f"SUCCESS: Requirement satisfied! ({page_count} >= 55 pages)")
                else:
                    print(f"WARNING: Current page count is {page_count}, target is at least 55.")
    except Exception as e:
        print(f"COM verification note: {e}")

if __name__ == "__main__":
    main()
