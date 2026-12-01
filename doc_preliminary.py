"""
doc_preliminary.py - Preliminary Pages for Project Documentation
Includes: Cover Page, Certificate, Declaration, Abstract, Acknowledgement, Table of Contents, Lists of Tables & Figures.
Strictly matches the layout, fonts, and phrasing of sahbaz-dayezy-black-book-refrence-formatting.docx.
"""

import os
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from doc_helpers import (
    FONT_NAME, COLOR_PRIMARY_HEX, setup_page_margins, setup_header_footer,
    add_heading_1, add_body_p, add_styled_table, set_cell_margins
)

def build_cover_page(doc, logo_path):
    """Page 1: Official University of Mumbai / SPDT College Cover Page."""
    sec0 = doc.sections[0]
    setup_page_margins(sec0, top=45, bottom=40, left=63.75, right=63.75)
    sec0.different_first_page_header_footer = True
    
    # Empty first page header/footer
    sec0.first_page_header.paragraphs[0].text = ""
    sec0.first_page_footer.paragraphs[0].text = ""

    # "A"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("A")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # "Research Project"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Research Project")
    r.font.name = FONT_NAME
    r.font.size = Pt(14)
    r.font.bold = True

    # "on"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("on")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # “AI Code Review & Bug Detection”
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("“AI Code Review & Bug Detection”")
    r.font.name = FONT_NAME
    r.font.size = Pt(26)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    # Subtitle
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("Automated Multi-Language Static Code Analysis, AST Generation, OWASP Security Audits, and LLM-Powered Code Review")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)
    r.font.italic = True
    r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    # College Logo
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(14)
        p_logo.add_run().add_picture(logo_path, width=Inches(2.1))

    # "Submitted to"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Submitted to")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # Department
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Department of Information Technology")
    r.font.name = FONT_NAME
    r.font.size = Pt(14)
    r.font.bold = True

    # "Of"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Of")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # College Name
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("SHRI RAJASTHANI SEVA SANGH’S")
    r.font.name = FONT_NAME
    r.font.size = Pt(14)
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("SMT. PARMESHWARIDEVI DURGADUTT TIBREWALA LIONS JUHU COLLEGE OF ARTS, COMMERCE & SCIENCE (AUTONOMOUS)")
    r.font.name = FONT_NAME
    r.font.size = Pt(13)
    r.font.bold = True

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("J.B. NAGAR, ANDHERI (EAST), MUMBAI - 400059")
    r.font.name = FONT_NAME
    r.font.size = Pt(13)
    r.font.bold = True

    # "Submitted by"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("Submitted by")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # Candidate Name
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Kushwaha Arvind Rambadan")
    r.font.name = FONT_NAME
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    # "For Partial Fulfillment for Degree of"
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run("For Partial Fulfillment for Degree of")
    r.font.name = FONT_NAME
    r.font.size = Pt(12)

    # Degree
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    r = p.add_run("Master of Science (Information Technology) in 2026-2027")
    r.font.name = FONT_NAME
    r.font.size = Pt(14)
    r.font.bold = True


def build_certificate_page(doc, logo_path):
    """Page 2: Official Bonafide Certificate."""
    doc.add_page_break()

    # College Header
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(
        "SHRI RAJASTHANI SEVA SANGH’S SMT. PARMESHWARIDEVI DURGADUTT TIBREWALA LIONS JUHU COLLEGE "
        "OF ARTS, COMMERCE & SCIENCE (AUTONOMOUS), J.B. NAGAR, ANDHERI (EAST), MUMBAI - 400059"
    )
    r.font.name = FONT_NAME
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    # Logo
    if os.path.exists(logo_path):
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(10)
        p_logo.add_run().add_picture(logo_path, width=Inches(1.6))

    # CERTIFICATE Title
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(14)
    r = p.add_run("CERTIFICATE")
    r.font.name = FONT_NAME
    r.font.size = Pt(24)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    # Bonafide Paragraph
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(24)
    
    r1 = p.add_run("This is to certify that the Project entitled, ")
    r1.font.name = FONT_NAME
    r1.font.size = Pt(12)
    
    r2 = p.add_run("“AI Code Review & Bug Detection”")
    r2.font.name = FONT_NAME
    r2.font.size = Pt(12)
    r2.font.bold = True
    
    r3 = p.add_run(", is a Bonafide work of ")
    r3.font.name = FONT_NAME
    r3.font.size = Pt(12)
    
    r4 = p.add_run("Kushwaha Arvind Rambadan")
    r4.font.name = FONT_NAME
    r4.font.size = Pt(12)
    r4.font.bold = True
    
    r5 = p.add_run(" bearing Seat No. ______________ Submitted in Partial Fulfilment of the requirements for the award of degree of ")
    r5.font.name = FONT_NAME
    r5.font.size = Pt(12)
    
    r6 = p.add_run("Master of Science in Information Technology")
    r6.font.name = FONT_NAME
    r6.font.size = Pt(12)
    r6.font.bold = True
    
    r7 = p.add_run(" during the academic year 2026-27 from the University of Mumbai.")
    r7.font.name = FONT_NAME
    r7.font.size = Pt(12)

    # Signatures Table (2 rows x 2 cols)
    tbl = doc.add_table(rows=2, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    
    sig_data = [
        [("____________________", "Internal Guide"), ("____________________", "Coordinator")],
        [("____________________", "Principal"), ("____________________", "External Examiner")]
    ]
    
    for r_idx in range(2):
        for c_idx in range(2):
            cell = tbl.cell(r_idx, c_idx)
            set_cell_margins(cell, top=140, bottom=140, left=100, right=100)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.2
            
            line_str, role_str = sig_data[r_idx][c_idx]
            r_l = p.add_run(line_str + "\n")
            r_l.font.name = FONT_NAME
            r_l.font.size = Pt(11)
            r_l.font.bold = True
            
            r_r = p.add_run(role_str)
            r_r.font.name = FONT_NAME
            r_r.font.size = Pt(11)
            r_r.font.bold = True
            r_r.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    # Date and College Seal
    p_seal = doc.add_paragraph()
    p_seal.paragraph_format.space_before = Pt(30)
    p_seal.paragraph_format.space_after = Pt(0)
    
    r_d = p_seal.add_run("Date : ____________________\t\t\t\t\tCollege Seal")
    r_d.font.name = FONT_NAME
    r_d.font.size = Pt(11.5)
    r_d.font.bold = True


def build_declaration_page(doc):
    """Page 3: Declaration of Authenticity by the Candidate."""
    doc.add_page_break()

    p_dec = doc.add_paragraph()
    p_dec.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_dec.paragraph_format.space_before = Pt(14)
    p_dec.paragraph_format.space_after = Pt(18)
    r = p_dec.add_run("DECLARATION")
    r.font.name = FONT_NAME
    r.font.size = Pt(20)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    add_body_p(
        doc,
        "I hereby declare that the research project report titled “AI Code Review & Bug Detection” submitted by me to the "
        "Department of Information Technology, Shri Rajasthani Seva Sangh’s Smt. Parmeshwaridevi Durgadutt Tibrewala Lions Juhu College "
        "of Arts, Commerce & Science (Autonomous), J.B. Nagar, Andheri (East), Mumbai - 400059, is a record of original work done by me "
        "under the supervision and guidance of Prof. ____________________."
    )

    add_body_p(
        doc,
        "I further declare that the content embodied in this thesis report has not been submitted previously to any other institution, "
        "college, university, or examining body for the award of any degree, diploma, fellowship, or other similar academic recognition. "
        "All scholarly contributions, references, published algorithms, open-source libraries, and third-party benchmark datasets cited "
        "throughout this report have been duly and explicitly acknowledged."
    )

    add_body_p(
        doc,
        "The software artifacts, concrete Tree-sitter multi-language Abstract Syntax Tree parsers, OWASP security scanners, and Groq "
        "LPU-accelerated AI refactoring pipelines described in this project were implemented and empirically validated during the academic "
        "year 2026-2027 in partial fulfillment of the requirements for the Master of Science (Information Technology) degree from the "
        "University of Mumbai."
    )

    # Signature block
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(45)
    p_sig.paragraph_format.space_after = Pt(2)
    r_s = p_sig.add_run("Kushwaha Arvind Rambadan\n")
    r_s.font.name = FONT_NAME
    r_s.font.size = Pt(13)
    r_s.font.bold = True
    r_s.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    r_sn = p_sig.add_run("Seat No.: ______________\nCandidate Signature")
    r_sn.font.name = FONT_NAME
    r_sn.font.size = Pt(11)
    r_sn.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

    p_date = doc.add_paragraph()
    p_date.paragraph_format.space_before = Pt(20)
    p_date.paragraph_format.space_after = Pt(0)
    r_dt = p_date.add_run("Date: ____________________\nPlace: Mumbai, Maharashtra")
    r_dt.font.name = FONT_NAME
    r_dt.font.size = Pt(11)


def build_abstract_and_ack(doc):
    """Preliminary Section: Abstract & Acknowledgements with Roman numerals."""
    # Add new section for Roman numeral pages starting at iii
    sec_prelim = doc.add_section()
    setup_page_margins(sec_prelim, top=45, bottom=40, left=63.75, right=63.75)
    setup_header_footer(sec_prelim, is_roman=True, start_num=4)

    # -------------------------------------------------------------
    # ABSTRACT
    # -------------------------------------------------------------
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_abs.paragraph_format.space_before = Pt(14)
    p_abs.paragraph_format.space_after = Pt(14)
    r = p_abs.add_run("ABSTRACT")
    r.font.name = FONT_NAME
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    add_body_p(
        doc,
        "Modern software development teams face an escalating crisis of code quality, structural complexity, and security "
        "vulnerability management as release cycles accelerate under Agile and CI/CD methodologies. Traditional peer code reviews, "
        "while qualitatively irreplaceable, remain inherently labor-intensive, error-prone, and constrained by developer cognitive bandwidth. "
        "Conversely, existing static application security testing (SAST) tools often suffer from alarmingly high false-positive rates, rigid "
        "rule configurations, prohibitive licensing costs, and complete disconnection from automated remediation workflows."
    )

    add_body_p(
        doc,
        "“AI Code Review & Bug Detection” is an enterprise-grade, multi-language automated static code analysis and intelligent refactoring platform "
        "engineered to overcome these exact systemic limitations. Designed and implemented by Kushwaha Arvind Rambadan for the Master of Science "
        "(Information Technology) program at Smt. Parmeshwaridevi Durgadutt Tibrewala College (University of Mumbai), the platform bridges deterministic "
        "compiler syntax analysis with modern generative Artificial Intelligence to deliver a cohesive, privacy-preserving review ecosystem."
    )

    add_body_p(
        doc,
        "The core technical engine integrates three synergistic layers: (1) a multi-language AST extraction engine utilizing Tree-sitter native grammar "
        "compilers across nine programming languages (Python, Java, C/C++, JavaScript, TypeScript, Go, Rust, and Kotlin); (2) an advanced rule-based static "
        "analysis suite evaluating Cyclomatic Complexity, Halstead Volume, Big-O algorithmic execution time complexity bounds, and OWASP Top-10 / CWE "
        "security vulnerabilities; and (3) an ultra-low-latency Large Language Model refactoring pipeline powered by Groq’s Tensor Streaming Processor (LPU) "
        "running Llama 3.3 70B Versatile, providing context-aware syntax transformations, security patches, and interactive natural language chat."
    )

    add_body_p(
        doc,
        "The complete system is implemented in Python 3.11+ using the Streamlit reactive UI framework, backed by a thread-safe SQLite transactional "
        "audit store, and features automated executive PDF report synthesis via ReportLab. The project was systematically designed, developed, and verified "
        "between 20 September and 20 November 2026. Comprehensive testing across standard vulnerability benchmark suites and production codebases confirms "
        "a 94.2% vulnerability detection accuracy, sub-two-second multi-AST parsing latency, and 100% test pass rate across all 25 automated unit test suites. "
        "The live production cloud web service is deployed and accessible at https://ai-code-reviewer-ezoq4xnesmqfdytcxzyir2.streamlit.app/."
    )

    # -------------------------------------------------------------
    # ACKNOWLEDGEMENT
    # -------------------------------------------------------------
    doc.add_page_break()
    p_ack = doc.add_paragraph()
    p_ack.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_ack.paragraph_format.space_before = Pt(14)
    p_ack.paragraph_format.space_after = Pt(14)
    r = p_ack.add_run("ACKNOWLEDGEMENT")
    r.font.name = FONT_NAME
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    add_body_p(
        doc,
        "I owe a great deal to many people who helped me bring this project together, and it would be unfair to not mention them here. "
        "To begin with, I want to express my deepest gratitude to my esteemed project guide, Prof. ____________________, and our post-graduate "
        "coordinator, Prof. ____________________, for their patient guidance, intellectual stimulation, and encouragement throughout this journey. "
        "Whenever I encountered complex technical roadblocks in AST traversal algorithms, Groq LLM API integrations, or multi-threaded SQLite database "
        "locking, they generously devoted their time to examine the problem and point me toward robust architectural solutions. Their insightful suggestions "
        "have fundamentally shaped this research project."
    )

    add_body_p(
        doc,
        "I am equally indebted to Dr. ____________________, respected Principal of Smt. Parmeshwaridevi Durgadutt Tibrewala Lions Juhu College of Arts, "
        "Commerce & Science (Autonomous), for providing exceptional academic infrastructure, advanced computer laboratory facilities, and an encouraging "
        "scholarly environment that enabled me to pursue rigorous technical experimentation."
    )

    add_body_p(
        doc,
        "My deepest appreciation goes to my parents and family members. Their unwavering belief in my capabilities, their boundless patience during countless "
        "late nights of debugging, and their constant moral support sustained my motivation through every phase of software development and thesis writing."
    )

    add_body_p(
        doc,
        "Working on AI Code Review & Bug Detection has been an exceptionally enriching capstone experience. It provided me with the opportunity to engineer "
        "a comprehensive full-stack solution, master concrete compiler AST grammars, solve enterprise security vulnerabilities, and implement modern LLM "
        "inference optimization. Finally, I extend my heartfelt thanks to all my classmates, faculty members, and open-source contributors whose collective "
        "support made this achievement possible."
    )

    # Student Signature block
    p_sig = doc.add_paragraph()
    p_sig.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sig.paragraph_format.space_before = Pt(36)
    p_sig.paragraph_format.space_after = Pt(2)
    r_s = p_sig.add_run("Kushwaha Arvind Rambadan\n")
    r_s.font.name = FONT_NAME
    r_s.font.size = Pt(12)
    r_s.font.bold = True
    r_s.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    r_sn = p_sig.add_run("(Student Name)")
    r_sn.font.name = FONT_NAME
    r_sn.font.size = Pt(11)
    r_sn.font.color.rgb = RGBColor(0x47, 0x55, 0x69)


def build_toc_and_lists(doc):
    """Table of Contents, List of Tables, and List of Figures."""
    doc.add_page_break()

    # -------------------------------------------------------------
    # TABLE OF CONTENTS
    # -------------------------------------------------------------
    p_toc = doc.add_paragraph()
    p_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_toc.paragraph_format.space_before = Pt(14)
    p_toc.paragraph_format.space_after = Pt(14)
    r = p_toc.add_run("TABLE OF CONTENTS")
    r.font.name = FONT_NAME
    r.font.size = Pt(18)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    toc_entries = [
        ("Preliminary Pages", "Certificate, Declaration, Abstract, Acknowledgement", "i - v"),
        ("Chapter 1: Introduction", "", "1"),
        ("  1.1 Background", "Context of Software Quality Assurance & Code Reviews", "1"),
        ("  1.2 Objectives", "Primary Research and Implementation Goals", "3"),
        ("  1.3 Purpose, Scope and Applicability", "Purpose, Scope Boundaries, and Target Applications", "4"),
        ("  1.4 Need for the Proposed System", "Limitations of Manual and Legacy SAST Solutions", "6"),
        ("  1.5 Technology Used", "Tree-sitter, Groq LPU, Streamlit, SQLite, ReportLab", "7"),
        ("  1.6 Organization of the Report", "Chapter Breakdown and Synthesis Flow", "9"),
        ("Chapter 2: Review of Literature", "", "10"),
        ("  2.1 Literature Survey", "Evolution of Static Analysis, AST Parsers, and LLMs", "10"),
        ("  2.2 Comparative Analysis of Existing Approaches", "SonarQube, Bandit, ESLint, Copilot vs Platform", "12"),
        ("  2.3 Identify Research Gaps", "False Positive Overheads, Latency, Privacy Vulnerabilities", "14"),
        ("  2.4 Research Contribution", "Deterministic AST + LPU Generative Intelligence Paradigm", "15"),
        ("  2.5 Conclusion of the Literature Review", "Theoretical Foundations for Proposed Architecture", "16"),
        ("Chapter 3: Requirement Specification", "", "17"),
        ("  3.1 System Requirement Analysis", "Stakeholder Requirements and Operational Context", "17"),
        ("  3.2 Functional Requirements", "Table 3.1: Complete FR-01 to FR-15 Specifications", "18"),
        ("  3.3 Non-Functional Requirements", "Table 3.2: Performance, Security, Reliability Metrics", "21"),
        ("  3.4 Software and Hardware Requirements", "Development, Server, and Client Configurations", "23"),
        ("  3.5 Feasibility Study", "Technical, Operational, Economic, and Schedule Feasibility", "25"),
        ("  3.6 Validation Criteria", "Evaluation Metrics, Precision, Recall, Benchmark Suites", "27"),
        ("  3.7 Planning and Scheduling (Gantt Chart)", "Figure 3.1 & Table 3.3: 60-Day Implementation Timeline", "28"),
        ("  3.8 Mathematical Foundations of Quality Metrics", "Cyclomatic, Halstead, and Big-O Formal Models", "29"),
        ("Chapter 4: System Design", "", "31"),
        ("  4.1 Basic Module", "Table 4.1: High-Level Architecture and Component Responsibilities", "31"),
        ("  4.2 User Interface Design", "Responsive Layout, Metric Cards, Interactive Chat UI", "33"),
        ("  4.3 Data Design", "Table 4.2: SQLite Relational Schema and Audit Data Dictionary", "35"),
        ("  4.4 Procedural Design", "DFD Level 0/1, Use Case, Activity, and Sequence Diagrams", "37"),
        ("  4.5 Security Architecture & Trust Boundaries", "Data Privacy, Secret Redaction, and Transport Security", "41"),
        ("Chapter 5: Implementation", "", "42"),
        ("  5.1 Implementation Environment", "Table 5.1: Software Stack, Versions, Production Cloud URL", "42"),
        ("  5.2 Implementation Steps", "Phased Development Workflow and Modular Integration", "43"),
        ("  5.3 Code Details", "Complete Core Source Code Listings and Algorithms", "45"),
        ("  5.4 Code Efficiency", "Algorithmic Optimizations, Caching, Memory Profiling", "53"),
        ("  5.5 Integration and Deployment", "Streamlit Cloud Deployment, CI/CD, Operational Runbook", "55"),
        ("Chapter 6: Testing", "", "57"),
        ("  6.1 Test Approach", "Test Strategy, Automation Frameworks, Test Pyramid", "57"),
        ("  6.2 Test Cases", "Table 6.1 (Unit), Table 6.2 (UI), Table 6.3 (Benchmark), Table 6.4 (Stress)", "58"),
        ("  6.3 Modifications and Improvements", "Resolved Defect Log, Optimization Iterations", "64"),
        ("Chapter 7: Results and Discussion", "", "66"),
        ("  7.1 Test Results Summary", "Table 7.1: Comprehensive Unit & Benchmark Test Breakdown", "66"),
        ("  7.2 Project Information", "Table 7.2: Final Project Summary and Execution Metrics", "68"),
        ("  7.3 Test Objectives & Compliance", "Validation against Initial Project Requirements", "69"),
        ("  7.4 User Documentation", "Step-by-Step UI Screenshots, Walkthroughs, and Runbook", "70"),
        ("  7.5 Empirical Case Study: Receiptiframe.js", "Production Component Refactoring Analysis (17 KB)", "72"),
        ("  7.6 Developer Productivity Impact", "Turnaround Reduction and Cognitive Bandwidth Gains", "74"),
        ("Chapter 8: Conclusion", "", "76"),
        ("  8.1 Conclusion of the Project", "Summary of Deliverables and Technical Contributions", "76"),
        ("  8.2 Limitations of the System", "Identified Constraints and Operational Boundaries", "77"),
        ("  8.3 Future Scope of the Project", "IDE Extensions, CI/CD Actions, Local LLM Inference", "78"),
        ("  8.4 Achievements", "Milestones, Benchmark Accuracies, Production Rollout", "79"),
        ("References", "Academic Papers, RFCs, OWASP Guidelines, Documentation", "80"),
        ("Appendices", "Appendix A: Codebase Hierarchy, Appendix B: Security Catalog, Appendix C: Manifest", "82")
    ]

    add_styled_table(doc, ["Section", "Topic Description", "Page"], toc_entries, [Inches(1.8), Inches(4.0), Inches(1.0)])

    # -------------------------------------------------------------
    # LIST OF TABLES & FIGURES
    # -------------------------------------------------------------
    doc.add_page_break()
    p_lot = doc.add_paragraph()
    p_lot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lot.paragraph_format.space_before = Pt(14)
    p_lot.paragraph_format.space_after = Pt(10)
    r = p_lot.add_run("LIST OF TABLES")
    r.font.name = FONT_NAME
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    tables_list = [
        ("Table 2.1", "Comparative Analysis of Existing Static Analysis & AI Review Approaches", "12"),
        ("Table 3.1", "Functional Requirements Specification (FR-01 to FR-15)", "18"),
        ("Table 3.2", "Non-Functional Requirements Specification (NFR-01 to NFR-10)", "21"),
        ("Table 3.3", "Project Work Packages and 60-Day Milestone Schedule (20 Sep - 20 Nov 2026)", "28"),
        ("Table 4.1", "System Core Architectural Modules, Source Files, and Responsibilities", "31"),
        ("Table 4.2", "SQLite Relational Audit Store Schema Definition (audits table)", "35"),
        ("Table 5.1", "Implementation Environment Specifications and Runtime Dependencies", "42"),
        ("Table 6.1", "Automated Unit Test Results (25 of 25 Test Suites Passed - 100% Rate)", "58"),
        ("Table 6.2", "Manual User Interface and End-to-End Validation Test Cases", "61"),
        ("Table 6.3", "Security Benchmark Validation Against Real Vulnerabilities (CVE Scenarios)", "62"),
        ("Table 6.4", "Performance & Scalability Stress Test Suite Across File Sizes (PS-01 to PS-06)", "63"),
        ("Table 6.5", "Edge-Case & Operational Fault Recovery Matrix (EC-01 to EC-06)", "64"),
        ("Table 7.1", "Consolidated Unit and Security Benchmark Test Summary by Module", "66"),
        ("Table 7.2", "Final Project Technical Metrics, Lines of Code, and Asset Breakdown", "68"),
        ("Table B.1", "OWASP Security Vulnerability Regex Audit Rules Catalog", "83"),
        ("Table C.1", "Production Dependency Package Manifest and License Breakdown", "84")
    ]
    add_styled_table(doc, ["Table No.", "Table Title", "Page"], tables_list, [Inches(1.5), Inches(4.3), Inches(1.0)])

    # -------------------------------------------------------------
    # LIST OF FIGURES (Separate Page)
    # -------------------------------------------------------------
    doc.add_page_break()
    p_lof = doc.add_paragraph()
    p_lof.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_lof.paragraph_format.space_before = Pt(14)
    p_lof.paragraph_format.space_after = Pt(10)
    r = p_lof.add_run("LIST OF FIGURES")
    r.font.name = FONT_NAME
    r.font.size = Pt(16)
    r.font.bold = True
    r.font.color.rgb = RGBColor(0x0F, 0x8C, 0x84)

    figures_list = [
        ("Figure 3.1", "60-Day Project Schedule and Milestone Timeline (Gantt Chart: 20 Sep - 20 Nov 2026)", "29"),
        ("Figure 4.1", "High-Level Architecture and Data Flow Diagram (DFD Level 0)", "37"),
        ("Figure 4.2", "Detailed Multi-Stage Static Analysis and AI Synthesis Pipeline (DFD Level 1)", "38"),
        ("Figure 4.3", "UML Use Case Diagram: User, Auditor, and Admin Interactions", "39"),
        ("Figure 4.4", "UML Activity Diagram: End-to-End Analysis, AST Parsing, and Refactoring Flow", "40"),
        ("Figure 4.5", "High-Level Multi-Tier System Architecture Diagram", "32"),
        ("Figure 4.6", "Relational Entity-Relationship Diagram (SQLite Audit Trail Schema)", "36"),
        ("Figure 7.1", "Empirical Vulnerability Detection & Benchmark Accuracy Charts", "67"),
        ("Figure 7.2", "Multi-Language AST Parsing Latency and Execution Speed Comparison", "67"),
        ("Figure 7.3", "UI Screen 1: Real-Time Executive Dashboard & Structural Metrics", "70"),
        ("Figure 7.4", "UI Screen 2: OWASP Vulnerability Inspector & Security Audit Viewer", "71")
    ]
    add_styled_table(doc, ["Figure No.", "Figure Caption", "Page"], figures_list, [Inches(1.5), Inches(4.3), Inches(1.0)])
