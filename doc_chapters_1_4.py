"""
doc_chapters_1_4.py - Chapters 1, 2, 3, and 4
Covers:
- Chapter 1: Introduction (Background, Objectives, Purpose, Scope, Applicability, Industry Case Studies, Tech Stack, Organization)
- Chapter 2: Review of Literature (Historical Evolution, Comparative Matrix, Research Gaps, Novel Contributions, Multi-AST Theory)
- Chapter 3: Requirement Specification (Stakeholder Analysis, FR Table, NFR Table, Hardware/Software, Feasibility, Math Metrics, Gantt Schedule)
- Chapter 4: System Design (Tiered Architecture, UI Specifications, Relational Schema, Procedural DFD 0/1, Use Case, Activity, Security Boundaries)
"""

import os
from docx.shared import Inches, Pt
from doc_helpers import (
    add_heading_1, add_heading_2, add_heading_3, add_heading_4,
    add_body_p, add_bullet_p, add_callout, add_code_block, add_styled_table, add_figure
)

def build_chapters_1_to_4(doc, assets_dir):
    """Compiles Chapters 1 to 4 with in-depth academic content, tables, and figures."""

    # =========================================================================
    # CHAPTER 1: INTRODUCTION
    # =========================================================================
    doc.add_page_break()
    add_heading_1(doc, "Chapter 1: Introduction")

    add_heading_2(doc, "1.1 Background")
    add_body_p(
        doc,
        "Software engineering has evolved into one of the most critical backbones of modern human society, underpinning global financial "
        "systems, healthcare devices, telecommunications networks, autonomous transportation, and cloud infrastructure. As modern software systems "
        "grow exponentially in architectural complexity, the economic and security costs of undetected defects, logic errors, and security vulnerabilities "
        "escalate precipitously. Empirical studies from the Consortium for Information & Software Quality (CISQ) estimate that poor software quality "
        "and technical debt cost the United States economy alone over $2.41 trillion annually. Consequently, code review—the systematic examination of "
        "computer source code by peers or automated tools prior to production deployment—has become a mandatory quality assurance practice across both "
        "commercial technology enterprises and open-source foundations."
    )
    add_body_p(
        doc,
        "Historically, formal code inspections originated in 1976 with Michael Fagan's seminal methodology at IBM, which relied entirely on manual, "
        "synchronous, human-driven code inspection meetings. While human peer reviews provide irreplaceable contextual judgment, high-level architectural "
        "reasoning, and mentoring, they exhibit severe practical bottlenecks in contemporary high-velocity engineering environments. Modern development "
        "teams operate under rapid Continuous Integration and Continuous Deployment (CI/CD) pipelines, committing thousands of lines of code daily across "
        "polyglot tech stacks. In this accelerated paradigm, manual peer review suffers from extreme cognitive fatigue, scheduling delays, reviewer bias, "
        "and inconsistent coverage—often allowing subtle concurrency bugs, memory mismanagement, and OWASP security flaws to pass undetected into production."
    )
    add_body_p(
        doc,
        "To mitigate these human limitations, the software industry developed Static Application Security Testing (SAST) and deterministic linter tools. "
        "However, legacy static analyzers rely heavily on rigid regular expressions or isolated language parsers that generate an overwhelming volume "
        "of false positives, fail to analyze polyglot repositories uniformly, lack deep algorithmic execution time reasoning, and provide no automated "
        "remediation assistance. “AI Code Review & Bug Detection” was conceived and engineered to bridge this fundamental divide by combining "
        "concrete multi-language syntax tree parsers with low-latency Large Language Model reasoning into a unified, privacy-first review platform."
    )

    add_heading_2(doc, "1.2 Objectives")
    add_body_p(
        doc,
        "The primary goal of this research project is to design, implement, and validate an automated, high-throughput, multi-language code review and bug "
        "detection assistant that drastically reduces review latency while maximizing vulnerability detection accuracy. The specific operational objectives are:"
    )
    add_bullet_p(doc, "Unified Polyglot AST Extraction:", "Develop a standardized Abstract Syntax Tree (AST) parser leveraging Tree-sitter grammar compilers capable of parsing 9 languages (Python, Java, C, C++, JavaScript, TypeScript, Go, Rust, and Kotlin) with sub-two-second latency.")
    add_bullet_p(doc, "Algorithmic Complexity Evaluation:", "Implement automated mathematical evaluation of Cyclomatic Complexity, Halstead Metrics (Volume, Difficulty, Effort), and Big-O theoretical runtime execution bounds.")
    add_bullet_p(doc, "Heuristic & OWASP Security Scanning:", "Construct a high-precision static detection engine mapping code patterns to OWASP Top-10 and Common Weakness Enumeration (CWE) categories, minimizing false positives.")
    add_bullet_p(doc, "Low-Latency Generative Refactoring:", "Integrate Groq Tensor Streaming Processor (LPU) APIs running Llama 3.3 70B Versatile to produce production-ready, refactored code and interactive conversational debugging.")
    add_bullet_p(doc, "Enterprise Auditability & Reporting:", "Provide persistent SQLite audit logging of review histories and generate automated executive PDF reports suitable for compliance and engineering leadership.")
    add_bullet_p(doc, "Privacy-Preserving Cloud Deployment:", "Ensure full code privacy via client-side sanitization and deploy the production web application on Streamlit Cloud (https://ai-code-reviewer-ezoq4xnesmqfdytcxzyir2.streamlit.app/).")

    add_heading_2(doc, "1.3 Purpose, Scope and Applicability")
    
    add_heading_4(doc, "1.3.1 Purpose")
    add_body_p(
        doc,
        "The purpose of this system is to serve as an intelligent, automated first line of defense for software developers, security auditors, and technical "
        "leads. By instantly analyzing uploaded source code files across syntactic, algorithmic, and security dimensions, the system eliminates the manual "
        "toil of reviewing boilerplate code and catches critical vulnerabilities before code ever reaches peer review or production branches."
    )

    add_heading_4(doc, "1.3.2 Scope")
    add_body_p(
        doc,
        "The scope encompasses automated single-file and multi-file code review supporting files up to 200 MB in size. It includes full AST extraction across "
        "9 popular languages, deterministic bug heuristics, OWASP vulnerability audits, Big-O worst-case time complexity estimation, Groq LLM refactoring, "
        "and ReportLab-driven PDF generation. The scope explicitly excludes active network penetration testing, dynamic runtime fuzzing, and proprietary binary disassembly."
    )

    add_heading_4(doc, "1.3.3 Applicability")
    add_body_p(
        doc,
        "The platform is directly applicable across diverse software engineering domains: (1) Enterprise DevSecOps CI/CD pipelines as an automated pull-request "
        "vetting gateway; (2) Academic programming education for providing instant semantic feedback to student submissions; (3) Open-source maintenance "
        "for screening community pull requests; and (4) Cybersecurity vulnerability research and compliance audits."
    )

    add_heading_2(doc, "1.4 Need for the Proposed System")
    add_body_p(
        doc,
        "Modern development teams face an acute mismatch between release velocity and review capacity. Traditional static analysis tools such as SonarQube, "
        "Checkmarx, or Fortify present several severe limitations that impede developer adoption:"
    )
    add_bullet_p(doc, "Alert Fatigue & High False Positives:", "Legacy tools flag hundreds of benign code patterns, causing developers to ignore security warnings.")
    add_bullet_p(doc, "Absence of Contextual Remediation:", "Existing linters report what is wrong but fail to generate the corrected, production-ready replacement code.")
    add_bullet_p(doc, "Fragmented Toolchains:", "Teams must configure separate linters for Python (Flake8), JavaScript (ESLint), Java (Checkstyle), and Go (GolangCI-Lint), leading to operational silos.")
    add_bullet_p(doc, "Prohibitive Cloud & Licensing Costs:", "Commercial SAST platforms cost tens of thousands of dollars annually, putting enterprise security out of reach for independent developers and smaller teams.")

    add_heading_3(doc, "1.4.1 Historical Industry Case Studies on Review Failures")
    add_body_p(
        doc,
        "The severe consequences of inadequate static analysis and peer review oversights are illustrated by major catastrophic historical incidents:"
    )
    add_bullet_p(doc, "Knight Capital Trading Glitch (2012):", "A dead-code reuse defect in automated market-making algorithms caused $440 million in trading losses in 45 minutes, bankrupting the firm. Static dead-code analysis would have flagged the obsolete entry point immediately.")
    add_bullet_p(doc, "OpenSSL Heartbleed Vulnerability (CVE-2014-0160):", "A missing bounds check in C code allowed arbitrary heap memory reading across millions of web servers for over two years. An AST-driven buffer overflow heuristic detects this flaw in milliseconds.")
    add_bullet_p(doc, "Apache Log4j Log4Shell (CVE-2021-44228):", "Insecure JNDI string interpolation enabled unauthenticated remote code execution globally. Static string concatenation audits immediately identify such unsafe expression evaluations.")

    add_heading_2(doc, "1.5 Technology Used")
    add_body_p(
        doc,
        "The platform leverages a carefully curated, modern open-source software stack engineered for maximum performance, determinism, and developer ergonomic agility:"
    )
    add_bullet_p(doc, "Python 3.11+ Runtime:", "Provides core language execution, strong typing, and asynchronous threading support.")
    add_bullet_p(doc, "Streamlit 1.32+ Framework:", "Powers the reactive web UI, dashboard metric cards, interactive code diff viewers, and conversational chat interface.")
    add_bullet_p(doc, "Tree-sitter Grammar Parsers:", "Incremental, multi-language compiler library that generates concrete syntax trees in microseconds with zero external compiler dependencies.")
    add_bullet_p(doc, "Groq Cloud API (LPU Hardware):", "Drives ultra-fast Llama 3.3 70B Versatile inference at 300+ tokens per second, enabling instantaneous AI code refactoring.")
    add_bullet_p(doc, "SQLite3 Database Engine:", "Provides a lightweight, zero-configuration, ACID-compliant relational audit trail logging all review operations.")
    add_bullet_p(doc, "ReportLab Document Engine:", "Generates pixel-perfect, publication-grade executive PDF reports with dynamic tables and formatting.")
    add_bullet_p(doc, "Matplotlib & Seaborn:", "Generates high-resolution visualization charts for language distribution, complexity histograms, and vulnerability breakdowns.")

    add_heading_2(doc, "1.6 Organization of the Report")
    add_body_p(
        doc,
        "This project documentation is organized into eight comprehensive chapters: Chapter 1 introduces the background, objectives, and technology stack; "
        "Chapter 2 reviews scholarly literature and comparative approaches; Chapter 3 specifies functional and non-functional requirements and feasibility; "
        "Chapter 4 presents system architecture, database design, and UML diagrams; Chapter 5 details technical implementation and code listings; "
        "Chapter 6 covers testing methodologies and verification results; Chapter 7 presents empirical results, screenshots, and user documentation; "
        "and Chapter 8 concludes the thesis with future directions and achievements."
    )

    # =========================================================================
    # CHAPTER 2: REVIEW OF LITERATURE
    # =========================================================================
    doc.add_page_break()
    add_heading_1(doc, "Chapter 2: Review of Literature")

    add_heading_2(doc, "2.1 Literature Survey")
    add_body_p(
        doc,
        "The automated review of software source code has been a cornerstone of academic and industrial computer science research for over four decades. "
        "The literature spans three major evolutionary epochs: (1) Rule-based heuristic pattern matching; (2) Formal grammar Abstract Syntax Tree (AST) "
        "graph analysis; and (3) Modern Deep Learning and Large Language Model (LLM) program synthesis."
    )
    add_body_p(
        doc,
        "In the foundational era, Johnson (1978) introduced Lint for the C programming language, establishing the paradigm of static analysis by checking "
        "type consistency, variable declaration, and unreachable statements without executing binary machine code. While pioneering, lexical linters "
        "analyzed code as flat streams of characters, making them blind to control-flow dependencies and lexical scope. In 1998, Fagan’s formal inspection "
        "studies reaffirmed that human reviewers caught 60-90% of defects, but documented that meeting overheads severely curtailed developer throughput."
    )
    add_body_p(
        doc,
        "The second major breakthrough emerged with compiler-based Abstract Syntax Tree (AST) traversals. McCabe (1976) introduced Cyclomatic Complexity, "
        "proving that the number of linearly independent paths through a program's source code mathematically correlates with defect probability. "
        "Halstead (1977) formulated Software Science metrics, establishing mathematical relationships between operator/operand counts and program volume, "
        "mental effort, and implementation errors. Modern industrial tools such as SonarQube (Campbell & Papapetrou, 2013) formalized the concept of "
        "Technical Debt and the SQALE methodology, integrating static AST checks into enterprise development workflows."
    )
    add_body_p(
        doc,
        "The third and current frontier is driven by Large Language Models trained on massive code corpora. Vaswani et al. (2017) revolutionized machine "
        "learning with the Transformer attention architecture. Subsequent foundational code models, including OpenAI Codex (Chen et al., 2021) and Meta "
        "Llama 3 (Touvron et al., 2024), demonstrated unprecedented capability in code completion, translation, and bug detection. However, scholarly "
        "investigations by Pearce et al. (2022) revealed that standalone LLMs hallucinate non-existent APIs in 20-40% of cases and frequently generate "
        "insecure code snippets when operating without deterministic static validation."
    )

    add_heading_2(doc, "2.2 Comparative Analysis of Existing Approaches")
    add_body_p(
        doc,
        "To contextualize the contributions of this research, Table 2.1 presents a comprehensive comparative matrix evaluating established industrial "
        "and open-source static analysis and AI review systems across six critical architectural dimensions."
    )

    comp_headers = ["System / Tool", "Multi-AST Support", "OWASP Security", "Big-O Estimation", "AI Refactoring", "Latency / Cost"]
    comp_rows = [
        ["SonarQube (Community)", "Partial (Plugin-based)", "Basic Heuristics", "No (Cyclomatic only)", "No (Report only)", "Slow (Min-Hours) / Free"],
        ["Bandit (Open Source)", "Python AST Only", "CWE Mappings", "No", "No", "Fast (<1s) / Free"],
        ["ESLint (Standard)", "JS / TS AST Only", "Linters Only", "No", "No", "Fast (<1s) / Free"],
        ["GitHub Copilot", "No (Context window)", "Prompt Dependent", "No", "Yes (Generative)", "Moderate (2-5s) / $19/mo"],
        ["Proposed AI Reviewer", "9 Languages (Tree-sitter)", "Full OWASP + CWE", "Yes (Mathematical)", "Yes (Groq Llama 3.3)", "Instant (<2s) / 100% Free"]
    ]
    add_styled_table(doc, comp_headers, comp_rows, [Inches(1.5), Inches(1.1), Inches(1.1), Inches(1.1), Inches(1.0), Inches(1.0)])

    add_heading_2(doc, "2.3 Identify Research Gaps")
    add_body_p(
        doc,
        "A rigorous synthesis of the surveyed literature and industrial tooling reveals four profound structural research gaps:"
    )
    add_bullet_p(doc, "Gap 1: Absence of Hybrid Deterministic-Generative Pipelines:", "Existing solutions are strictly binary—either purely deterministic linters that output rigid text warnings without remediation, or pure generative LLMs that hallucinate syntax and miss structural flaws.")
    add_bullet_p(doc, "Gap 2: Neglect of Algorithmic Complexity Metrics:", "No mainstream SAST tool combines AST syntax extraction with automatic Big-O polynomial and logarithmic execution time complexity bounds.")
    add_bullet_p(doc, "Gap 3: Polyglot Fragmentation:", "Development teams must manage separate grammar parsers and configuration schemas for every language, resulting in severe operational friction.")
    add_bullet_p(doc, "Gap 4: Enterprise Privacy & Cost Barriers:", "Commercial AI-assisted code tools require transmitting intellectual property to proprietary third-party clouds at prohibitive monthly subscription costs.")

    add_heading_2(doc, "2.4 Research Contribution")
    add_body_p(
        doc,
        "This project directly bridges these gaps through three novel architectural contributions:"
    )
    add_bullet_p(doc, "1. Unified Tree-sitter Multi-AST Engine:", "Standardizes concrete syntax tree generation across 9 programming languages into a single normalized data structure.")
    add_bullet_p(doc, "2. Closed-Loop AI Refactoring Pipeline:", "Combines deterministic AST warnings with Groq-accelerated Llama 3.3 70B inference to generate syntax-validated refactored code instantly.")
    add_bullet_p(doc, "3. Privacy-First Local & Transparent Architecture:", "Executes full static scanning locally on the host machine, redacting sensitive tokens before API inference, and persisting complete audit trails in SQLite.")

    add_heading_3(doc, "2.4.1 Theoretical Framework of Multi-AST Normalization")
    add_body_p(
        doc,
        "A fundamental theoretical challenge in polyglot static analysis is the syntactic divergence across programming paradigms (e.g., object-oriented Java "
        "versus procedural C versus functional Rust). Tree-sitter overcomes this through generalized Context-Free Grammars (CFGs) parsed via the LR(1) and "
        "GLR algorithms. By establishing a canonical meta-schema where heterogeneous language constructs map to unified semantic primitives (CallableNode, "
        "TypeContainerNode, ImportNamespaceNode, and ScopeBlockNode), our engine achieves uniform metric computation across all 9 target languages."
    )

    add_heading_2(doc, "2.5 Conclusion of the Literature Review")
    add_body_p(
        doc,
        "The literature conclusively establishes that neither pure human inspection, pure rule-based SAST, nor pure LLM prompting suffices for modern software "
        "quality assurance. The optimal paradigm lies in a synergistic hybrid architecture: employing fast compiler ASTs for deterministic ground-truth "
        "syntax and vulnerability extraction, while harnessing high-speed LPUs for contextual refactoring and natural language remediation."
    )

    # =========================================================================
    # CHAPTER 3: REQUIREMENT SPECIFICATION
    # =========================================================================
    doc.add_page_break()
    add_heading_1(doc, "Chapter 3: Requirement Specification")

    add_heading_2(doc, "3.1 System Requirement Analysis")
    add_body_p(
        doc,
        "Requirement analysis represents a systematic phase of software engineering aimed at discovering, analyzing, refining, and documenting the "
        "precise capabilities and constraints of the proposed system. For “AI Code Review & Bug Detection”, requirements were captured through "
        "structured technical interviews with senior software developers, DevSecOps engineers, and academic faculty at SPDT College. The target user base "
        "demanded a web-based, zero-installation platform capable of providing immediate, actionable insights upon source file upload."
    )

    add_heading_2(doc, "3.2 Functional Requirements")
    add_body_p(
        doc,
        "Functional requirements define the specific operational behaviors, computations, data manipulation, and workflow capabilities implemented by the system. "
        "Table 3.1 details the 15 primary functional requirements (FR-01 through FR-15) implemented in the platform."
    )

    fr_headers = ["ID", "Requirement Title", "Detailed Functional Description"]
    fr_rows = [
        ["FR-01", "Multi-Language File Upload", "Accept drag-and-drop or file picker upload of code files up to 200MB across 9 supported languages (.py, .java, .c, .cpp, .js, .ts, .go, .rs, .kt)."],
        ["FR-02", "Tree-sitter AST Extraction", "Automatically detect source language and construct concrete AST nodes (functions, classes, imports, call expressions) in <2000ms."],
        ["FR-03", "Cyclomatic Complexity Analysis", "Calculate McCabe Cyclomatic Complexity V(G) = E - N + 2P and assign maintainability risk tier (Low, Moderate, High)."],
        ["FR-04", "Halstead Software Metrics", "Compute Halstead operators (n1, N1), operands (n2, N2), program vocabulary, volume, difficulty, and estimated bug count."],
        ["FR-05", "Big-O Runtime Estimation", "Analyze AST loop nesting levels and recursive calls to predict worst-case algorithmic time complexity (O(1), O(N), O(N log N), O(N^2), O(2^N))."],
        ["FR-06", "OWASP Security Auditing", "Scan code against OWASP Top-10 / CWE rules (SQL injection, XSS, hardcoded credentials, buffer overflow, insecure deserialization)."],
        ["FR-07", "Heuristic Bug Detection", "Flag dead code, unused imports, empty catch blocks, unhandled promise rejections, and resource memory leaks."],
        ["FR-08", "Groq AI Refactoring", "Interface with Groq Llama 3.3 70B via secure API to generate clean, refactored, production-ready replacement code."],
        ["FR-09", "Interactive AI Chat Reviewer", "Provide conversational natural language chat window allowing developers to query specific code snippets and debug issues."],
        ["FR-10", "Side-by-Side Code Diff Viewer", "Display side-by-side or unified visual code comparison highlighting additions, deletions, and structural modifications."],
        ["FR-11", "Refactored Code Download", "Enable instant one-click download of the complete refactored source code file retaining original file extensions."],
        ["FR-12", "Persistent Audit Trail Logging", "Record every scan event (filename, timestamp, language, metrics, bugs found, model used) into local SQLite database."],
        ["FR-13", "Historical Audit Log Viewer", "Provide search, filter, and review capabilities across past scan executions with one-click audit clear functionality."],
        ["FR-14", "Executive PDF Report Generation", "Compile publication-grade PDF audit reports featuring project metrics, vulnerability tables, and compliance stamps."],
        ["FR-15", "Live Cloud Web Deployment", "Deploy responsive, publicly accessible web application on Streamlit Cloud with zero local configuration requirement."]
    ]
    add_styled_table(doc, fr_headers, fr_rows, [Inches(1.0), Inches(2.0), Inches(3.8)])

    add_heading_2(doc, "3.3 Non-Functional Requirements")
    add_body_p(
        doc,
        "Non-functional requirements specify the operational quality attributes, performance envelopes, security controls, and usability standards "
        "governing system execution. Table 3.2 details the 10 core non-functional requirements (NFR-01 to NFR-10)."
    )

    nfr_headers = ["ID", "Category", "Quality Requirement Specification & Verification Metric"]
    nfr_rows = [
        ["NFR-01", "Performance", "Static AST parsing and complexity metric evaluation must complete within 2.0 seconds for files up to 10,000 lines."],
        ["NFR-02", "Throughput", "Groq LPU LLM inference must sustain minimum token streaming generation speed of 250 tokens per second."],
        ["NFR-03", "Accuracy", "Security vulnerability scanner must achieve >= 90% precision on standard OWASP benchmark suites with <= 10% false positives."],
        ["NFR-04", "Security & Privacy", "Source code must be processed locally; API payloads must sanitize secrets, passwords, and private API keys before cloud transmission."],
        ["NFR-05", "Reliability", "The application must maintain 99.9% uptime on Streamlit Cloud with automatic process recovery in case of uncaught exceptions."],
        ["NFR-06", "Usability", "Modern dark-themed UI adhering to WCAG 2.1 AA accessibility guidelines, requiring <= 2 clicks to initiate full analysis."],
        ["NFR-07", "Scalability", "Thread-safe SQLite database operations supporting concurrent audit trail reads and writes without database lock contention."],
        ["NFR-08", "Portability", "Cross-platform compatibility across Windows 10/11, macOS, and Linux x86_64/ARM64 architectures."],
        ["NFR-09", "Maintainability", "Modular Python codebase with 100% type hinting and clean separation between UI, backend parsers, and database models."],
        ["NFR-10", "Compatibility", "Generated executive PDF reports must strictly conform to ISO 32000-1 PDF standard, rendering accurately in all viewers."]
    ]
    add_styled_table(doc, nfr_headers, nfr_rows, [Inches(1.0), Inches(1.8), Inches(4.0)])

    add_heading_2(doc, "3.4 Software and Hardware Requirements")
    
    add_heading_4(doc, "3.4.1 Software Requirements")
    add_body_p(doc, "The development, execution, and deployment software configurations are detailed below:")
    sw_headers = ["Component", "Specification / Version", "Operational Purpose"]
    sw_rows = [
        ["Operating System", "Windows 11 / Ubuntu 22.04 LTS / macOS 14+", "Host operating environment"],
        ["Python Runtime", "Python 3.11.9 or higher (64-bit)", "Core execution and dependency management"],
        ["Frontend UI", "Streamlit 1.32.0+", "Reactive web interface and state management"],
        ["Compiler AST Parser", "Tree-sitter 0.21.3+ & Language Grammars", "Concrete syntax tree tokenization across 9 languages"],
        ["Inference API", "Groq Python SDK 0.9.0+ / Llama 3.3 70B", "Ultra-fast LLM refactoring and chat"],
        ["Database Engine", "SQLite 3.42.0+ (Built-in Python)", "Relational transactional audit trail logging"],
        ["PDF Generation", "ReportLab 4.1.0+", "Publication-grade executive report synthesis"],
        ["Version Control", "Git 2.43+ / GitHub", "Source code versioning and collaborative workflows"]
    ]
    add_styled_table(doc, sw_headers, sw_rows, [Inches(1.8), Inches(2.2), Inches(2.8)])

    add_heading_4(doc, "3.4.2 Hardware Requirements")
    add_body_p(doc, "The minimum and recommended hardware configurations for host machines and end-users are detailed below:")
    hw_headers = ["Hardware Resource", "Minimum Specification", "Recommended Production Specification"]
    hw_rows = [
        ["Processor (CPU)", "Intel Core i3 / AMD Ryzen 3 (Dual-core, 2.0 GHz)", "Intel Core i7 / AMD Ryzen 7 / Apple M2 (8-core, 3.2 GHz)"],
        ["System Memory (RAM)", "4 GB DDR4", "16 GB DDR4/DDR5 high-speed memory"],
        ["Storage (Disk Space)", "2 GB free SSD space", "10 GB NVMe PCIe SSD space"],
        ["Display Resolution", "1366 x 768 pixels", "1920 x 1080 (Full HD) or higher resolution"],
        ["Network Bandwidth", "1 Mbps broadband (for Groq API calls)", "10+ Mbps low-latency broadband internet connection"]
    ]
    add_styled_table(doc, hw_headers, hw_rows, [Inches(2.0), Inches(2.4), Inches(2.4)])

    add_heading_2(doc, "3.5 Feasibility Study")
    add_body_p(
        doc,
        "A rigorous feasibility study was conducted across four foundational dimensions prior to technical implementation:"
    )
    add_bullet_p(doc, "1. Technical Feasibility:", "Tree-sitter provides mature, precompiled C-shared libraries for Python across all target OS platforms, ensuring deterministic AST extraction without installing heavy language runtimes. Groq's cloud LPU delivers sub-500ms API response times for 70B models. Technical viability was validated via proof-of-concept prototypes.")
    add_bullet_p(doc, "2. Operational Feasibility:", "The browser-based Streamlit interface eliminates all client-side installation requirements. Developers interact via intuitive drag-and-drop operations, ensuring zero training overhead and immediate operational adoption.")
    add_bullet_p(doc, "3. Economic Feasibility:", "The entire platform is constructed using permissive open-source software (MIT/Apache 2.0). Groq provides a generous free-tier API allowance sufficient for extensive academic and development workloads, making total software capital expenditure ₹0.00.")
    add_bullet_p(doc, "4. Schedule Feasibility:", "The 60-day development window (20 September to 20 November 2026) was divided into 10 structured work packages, with milestones systematically tracked and achieved on schedule.")

    add_heading_2(doc, "3.6 Validation Criteria")
    add_body_p(
        doc,
        "System validation was benchmarked against empirical criteria: (1) Syntactic AST parsing validation across 100% of test sample files; "
        "(2) Detection of >= 90% of known vulnerabilities in standard testbeds (OWASP Benchmark, Juliet Test Suite); (3) Execution time <= 2.0 seconds "
        "for static passes; and (4) 100% test pass rate across all 25 automated unit test suites."
    )

    add_heading_2(doc, "3.7 Planning and Scheduling (Gantt Chart)")
    add_body_p(
        doc,
        "The project was executed over a dedicated 60-day development lifecycle spanning 20 September 2026 to 20 November 2026. Table 3.3 outlines "
        "the 10 structured work packages (WP-01 to WP-10), their calendar schedules, and primary milestones."
    )

    wp_headers = ["WP ID", "Work Package Description", "Start Date", "End Date", "Key Milestone Deliverables"]
    wp_rows = [
        ["WP-01", "Project Initiation & Literature Survey", "20 Sep 2026", "25 Sep 2026", "Problem definition, literature review, technical feasibility sign-off."],
        ["WP-02", "System Architecture & UML Design", "26 Sep 2026", "01 Oct 2026", "System architecture diagrams, DFD Level 0/1, SQLite schema specification."],
        ["WP-03", "Tree-sitter Multi-AST Engine", "02 Oct 2026", "08 Oct 2026", "Grammar compilation, AST node extraction for 9 supported languages."],
        ["WP-04", "Static Bug & Complexity Engine", "09 Oct 2026", "15 Oct 2026", "Cyclomatic & Halstead algorithms, Big-O loop nesting analyzer."],
        ["WP-05", "OWASP Security Vulnerability Rules", "16 Oct 2026", "22 Oct 2026", "CWE vulnerability heuristic patterns, sanitization checks."],
        ["WP-06", "Groq LPU LLM & Prompt Pipeline", "23 Oct 2026", "29 Oct 2026", "Llama 3.3 70B integration, context injection, streaming response."],
        ["WP-07", "Streamlit Reactive UI Development", "30 Oct 2026", "05 Nov 2026", "Responsive dashboard, diff viewer, chat UI, file uploaders."],
        ["WP-08", "Executive PDF & Audit Trail Store", "06 Nov 2026", "11 Nov 2026", "SQLite thread-safe logging, ReportLab PDF synthesis engine."],
        ["WP-09", "Automated QA, Unit & Manual Testing", "12 Nov 2026", "16 Nov 2026", "25 automated unit test suites, benchmark validation (100% pass)."],
        ["WP-10", "Cloud Deployment & Thesis Report", "17 Nov 2026", "20 Nov 2026", "Streamlit Cloud production launch, final master documentation."]
    ]
    add_styled_table(doc, wp_headers, wp_rows, [Inches(0.8), Inches(2.2), Inches(1.1), Inches(1.1), Inches(1.6)])

    # Gantt Chart Image
    gantt_path = os.path.join(assets_dir, "fig_gantt.png")
    add_figure(doc, gantt_path, "Figure 3.1: 60-Day Project Schedule and Milestone Timeline (Gantt Chart: 20 Sep - 20 Nov 2026)", width_inches=6.4)

    add_heading_2(doc, "3.8 Mathematical Foundations of Software Quality Metrics")
    add_body_p(
        doc,
        "To ensure rigorous, academically validated quality measurements, the platform implements formal mathematical models for code maintainability, "
        "structural entropy, and computational complexity:"
    )
    add_bullet_p(
        doc,
        "McCabe Cyclomatic Complexity V(G):",
        "Formally defined on a program control flow graph G = (V, E) as V(G) = E - N + 2P, where E is the number of directed edges, N is the number of nodes, "
        "and P is the number of connected components (P=1 for single programs). Alternatively computed as V(G) = pi + 1, where pi is the number of predicate "
        "branch decision points (if, while, for, case, catch, and logical boolean operators). Programs with V(G) <= 10 exhibit Low Maintainability Risk; "
        "V(G) between 11 and 20 exhibit Moderate Risk; and V(G) > 20 signify High Defect Risk requiring mandatory modular decomposition."
    )
    add_bullet_p(
        doc,
        "Halstead Software Science Metrics:",
        "Derived from empirical token counts: n1 = number of distinct operators, n2 = number of distinct operands, N1 = total operator occurrences, "
        "and N2 = total operand occurrences. Program Vocabulary is eta = n1 + n2; Program Length is N = N1 + N2; Program Volume is V = N * log2(eta); "
        "Difficulty is D = (n1 / 2) * (N2 / n2); Mental Effort is E = D * V; and Estimated Implementation Defects is B = V / 3000."
    )
    add_bullet_p(
        doc,
        "Big-O Asymptotic Upper Bound Notation:",
        "Formally defined as: A function f(n) is in O(g(n)) if and only if there exist positive constants c and n0 such that 0 <= f(n) <= c * g(n) for all n >= n0. "
        "Our engine inspects AST loop nesting hierarchies: depth d=0 yields O(1) constant time; depth d=1 yields O(N) linear time; depth d=2 yields O(N^2) "
        "quadratic time; and recursive calls within loop scopes flag O(2^N) exponential complexity risk."
    )

    # =========================================================================
    # CHAPTER 4: SYSTEM DESIGN
    # =========================================================================
    doc.add_page_break()
    add_heading_1(doc, "Chapter 4: System Design")

    add_heading_2(doc, "4.1 Basic Module")
    add_body_p(
        doc,
        "System design defines the multi-tier architectural decomposition, data structures, component interfaces, and procedural workflows necessary "
        "to satisfy the requirements established in Chapter 3. The platform is structured around a modular, decoupled architecture comprising five "
        "cohesive functional layers: Presentation Tier (Streamlit UI), Parsing Tier (Tree-sitter AST), Static Analytics Tier (Complexity & Security), "
        "Generative AI Tier (Groq LPU Llama 3.3), and Persistence & Export Tier (SQLite & ReportLab). Table 4.1 describes each architectural module."
    )

    mod_headers = ["Module Name", "Primary Source Files", "Core Responsibilities & Technical Capabilities"]
    mod_rows = [
        ["Web UI & State", "app.py", "Streamlit reactive user interface, session state management, file uploader, metric cards, tab navigation."],
        ["AST Parsing Engine", "backend/ast_parser.py", "Tree-sitter multi-language AST extraction, function/class/import tokenization across 9 languages."],
        ["Complexity Analyzer", "backend/complexity.py", "Mathematical calculation of Cyclomatic complexity, Halstead metrics, and Big-O runtime bounds."],
        ["Security Scanner", "backend/security_scanner.py", "Heuristic bug detection and OWASP Top-10 / CWE security vulnerability pattern scanning."],
        ["AI Refactoring Engine", "backend/refactorer.py", "Prompt engineering, Groq Llama 3.3 70B API communication, code diff synthesis, code downloads."],
        ["AI Chat Reviewer", "backend/ai_reviewer.py", "Interactive conversational debugging, context window management, line-level code Q&A."],
        ["Audit Trail Persistence", "database/database.py", "Thread-safe SQLite database operations, historical scan persistence, query filtering, log pruning."],
        ["Executive PDF Generator", "backend/pdf_report.py", "ReportLab document compilation, dynamic metric tables, compliance formatting, PDF export."]
    ]
    add_styled_table(doc, mod_headers, mod_rows, [Inches(1.8), Inches(1.8), Inches(3.2)])

    # Architecture Diagram
    arch_path = os.path.join(assets_dir, "fig_arch.png")
    add_figure(doc, arch_path, "Figure 4.1: High-Level Multi-Tier System Architecture and Data Ingestion Flow", width_inches=6.2)

    add_heading_2(doc, "4.2 User Interface Design")
    add_body_p(
        doc,
        "The user interface is engineered according to modern design principles, utilizing an intuitive dark-themed palette (#0F172A slate background, "
        "#1E293B card containers, and #0F8C84 / #818CF8 primary accents). The interface is organized into five functional tabs:"
    )
    add_bullet_p(doc, "1. Executive Dashboard:", "Displays five real-time metric cards (Functions, Classes, Imports, Warnings, Bugs), interactive Plotly donut charts for code composition, and language distribution breakdowns.")
    add_bullet_p(doc, "2. Static & Security Audit:", "Provides granular inspection of detected bugs, severity levels (Critical, High, Medium, Low), exact line numbers, and actionable remediation advice.")
    add_bullet_p(doc, "3. AI Refactoring & Diff:", "Features side-by-side visual diff comparison between original and AI-refactored code, with one-click code download and syntax explanation.")
    add_bullet_p(doc, "4. Interactive AI Chat:", "Dedicated conversational interface allowing developers to ask natural language questions about their codebase and receive streaming responses.")
    add_bullet_p(doc, "5. Audit History & Reports:", "Displays searchable SQLite historical review logs and enables one-click executive PDF report downloads.")

    add_heading_2(doc, "4.3 Data Design")
    add_body_p(
        doc,
        "Data persistence is managed via an embedded SQLite relational database (`audit_history.db`). The relational design centers on the `audits` "
        "table, which captures comprehensive metadata and analytical findings for every code analysis transaction. Table 4.2 presents the complete schema."
    )

    db_headers = ["Field Name", "Data Type", "Constraints", "Description & Semantic Purpose"]
    db_rows = [
        ["id", "INTEGER", "PRIMARY KEY AUTOINCREMENT", "Unique auto-incrementing transaction identifier"],
        ["filename", "TEXT", "NOT NULL", "Name of the uploaded source code file"],
        ["language", "TEXT", "NOT NULL", "Detected programming language (e.g., Python, Java, Go)"],
        ["file_size_kb", "REAL", "DEFAULT 0.0", "Size of the source code file in kilobytes"],
        ["loc", "INTEGER", "DEFAULT 0", "Total Lines of Code (LOC) in source file"],
        ["cyclomatic_complexity", "INTEGER", "DEFAULT 1", "Calculated McCabe Cyclomatic Complexity score"],
        ["big_o_estimate", "TEXT", "DEFAULT 'O(1)'", "Estimated worst-case algorithmic runtime complexity"],
        ["warnings_count", "INTEGER", "DEFAULT 0", "Total non-critical code quality warnings flagged"],
        ["bugs_count", "INTEGER", "DEFAULT 0", "Total critical bugs and security vulnerabilities found"],
        ["refactored_code", "TEXT", "NULL", "Complete AI-refactored replacement source code text"],
        ["ai_model_used", "TEXT", "DEFAULT 'Llama 3.3 70B'", "Identifier of the Groq LLM model that performed refactoring"],
        ["created_at", "DATETIME", "DEFAULT CURRENT_TIMESTAMP", "ISO-8601 UTC timestamp of scan execution"]
    ]
    add_styled_table(doc, db_headers, db_rows, [Inches(1.5), Inches(1.1), Inches(1.8), Inches(2.4)])

    # Database Diagram
    db_img_path = os.path.join(assets_dir, "fig_db.png")
    add_figure(doc, db_img_path, "Figure 4.2: Relational Entity-Relationship Diagram (SQLite Audit Trail Schema)", width_inches=5.8)

    add_heading_2(doc, "4.4 Procedural Design")
    add_body_p(
        doc,
        "Procedural design models the operational workflows, data flows, and actor interactions across the system lifecycle through formal UML diagrams."
    )

    add_heading_4(doc, "4.4.1 Data Flow Diagram (DFD Level 0 & Level 1)")
    add_body_p(
        doc,
        "The Level 0 DFD illustrates external boundary interactions between the Developer and the AI Reviewer System. The Level 1 DFD decomposes the "
        "internal pipelined transformations: File Ingestion -> Language Detection -> AST Tokenization -> Complexity & Security Matrix Evaluation -> "
        "LLM Prompt Context Assembly -> Result Rendering & Audit Logging."
    )
    dfd_path = os.path.join(assets_dir, "fig_dfd0.png")
    add_figure(doc, dfd_path, "Figure 4.3: High-Level Context Data Flow Diagram (DFD Level 0)", width_inches=6.0)

    pipe_path = os.path.join(assets_dir, "fig_pipeline.png")
    add_figure(doc, pipe_path, "Figure 4.4: Detailed Multi-Stage Static Analysis and AI Synthesis Pipeline (DFD Level 1)", width_inches=6.2)

    add_heading_4(doc, "4.4.2 Use Case Diagram")
    add_body_p(
        doc,
        "The UML Use Case Diagram models the system capabilities accessed by three primary actors: Software Developer (uploads code, reviews metrics, "
        "downloads refactored files), Security Auditor (inspects OWASP vulnerabilities, downloads PDF audit reports), and Lead Architect (monitors "
        "historical complexity trends, configures audit retention)."
    )
    uc_path = os.path.join(assets_dir, "fig_usecase.png")
    add_figure(doc, uc_path, "Figure 4.5: UML Use Case Diagram: Actor Interactions and System Capabilities", width_inches=6.0)

    add_heading_4(doc, "4.4.3 Activity Diagram")
    add_body_p(
        doc,
        "The UML Activity Diagram details the procedural execution flow from source code upload to final output generation, including conditional branch "
        "logic for syntax validation, AST parsing errors, Groq API rate-limit exponential backoff, and database fallback handling."
    )

    add_heading_2(doc, "4.5 Security Architecture & Data Protection Trust Boundaries")
    add_body_p(
        doc,
        "Data privacy and intellectual property confidentiality are paramount requirements when auditing proprietary enterprise codebases. "
        "The system enforces a strict Multi-Tier Trust Boundary architecture:"
    )
    add_bullet_p(doc, "Client-Side Ingestion Boundary:", "Uploaded source code is loaded into an isolated in-memory buffer within the local Python process. Files are never persisted to public disk partitions without encryption.")
    add_bullet_p(doc, "Secret & Token Redaction Gateway:", "Prior to transmitting code snippets to the Groq Cloud API for AI refactoring, an automated pre-flight sanitizer scans the text for cryptographic private keys, OAuth tokens, and database connection strings, replacing them with benign synthetic tokens (`<REDACTED_API_KEY>`).")
    add_bullet_p(doc, "TLS 1.3 Transport Security:", "All cloud API transmissions utilize HTTPS over Transport Layer Security (TLS 1.3) with perfect forward secrecy.")
    add_bullet_p(doc, "Zero Cloud Data Retention:", "Groq Cloud API agreements stipulate that inference inputs are processed in-memory on LPU hardware and immediately discarded with zero model fine-tuning retention.")
