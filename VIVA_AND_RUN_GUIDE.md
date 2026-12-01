# 🎓 Read, Run, Flow & Viva Preparation Guide
**Project:** AI Code Review & Bug Detection  
**Live App:** https://ai-code-reviewer-ezoq4xnesmqfdytcxzyir2.streamlit.app/

This guide gives you **everything needed for your Viva / Interview Examination**:
1. **READ** — Project Summary & Architecture (what to say in 60 seconds)
2. **RUN** — Exact steps to run the project locally on Windows
3. **FLOW** — End-to-end execution flow from file upload to PDF report (module-by-module)
4. **LIVE DEMO SCRIPT** — Step-by-step guide to demonstrate the app to the examiner
5. **VIVA Q&A** — Most likely examiner questions with crisp, accurate answers

---

## 1. 📖 READ — Project Summary (Elevator Pitch for Viva)

> **"Sir/Ma'am, my project is *AI Code Review & Bug Detection*. It is a multi-language automated code review platform built with Python, Streamlit, Python AST, Tree-sitter, SQLite, ReportLab, and Groq LLM API. It supports 9 programming languages — Python, Java, C, C++, JavaScript, TypeScript, Go, Rust, and Kotlin.  
> When a developer uploads a source file, the system first runs fast, deterministic local static analysis (AST parsing, bug detection, Big-O time complexity estimation, and security vulnerability scanning) — which works even offline without an API key. Then, if the Groq API key is configured, it sends grounded static findings and code context to the LLM for deep code review, interactive Q&A chat, and automated refactoring. Every scan is saved in SQLite (`code_review.db`) for history and trend tracking, and users can export a complete ReportLab PDF report."**

### Core Tech Stack (Verified from Codebase)
| Layer | Technology / Library | Purpose in Project |
| :--- | :--- | :--- |
| **Frontend UI** | `streamlit==1.58.0`, `plotly==5.24.1`, `pandas==2.2.3` | 7-tab interactive dashboard, charts, sample loaders, audit trail |
| **Python Parser** | Built-in Python `ast` (`backend/parser.py`, `backend/analyzer.py`) | Fast native AST parsing for `.py` files |
| **Multi-Language Parser** | `tree-sitter==0.21.3`, `tree-sitter-languages==1.10.2` | Concrete syntax tree parsing for Java, C, C++, JS, TS, Go, Rust, Kotlin |
| **AI / LLM Engine** | `groq==1.5.0`, `python-dotenv==1.0.1` (`backend/groq_client.py`) | Grounded AI review, refactoring, and code Q&A (`DEFAULT_MODEL = "openai/gpt-oss-120b"`) |
| **Database** | Built-in `sqlite3` (`database/database.py` -> `code_review.db`) | Stores `analysis_history` rows with automatic schema migration |
| **PDF Reports** | `reportlab==4.2.5` (`backend/pdf_report.py`) | Generates downloadable review reports in `reports/` |

---

## 2. ▶️ RUN — How to Run the Project Locally

### Prerequisites
- Python 3.10+ (project `.venv` uses Python 3.11)
- Virtual environment `.venv` with packages from `requirements.txt`
- Optional (for AI tabs): A free `GROQ_API_KEY` from `https://console.groq.com/keys` stored in `.env` (or entered directly in the Streamlit sidebar)

### Option A: One-Click Scripts (Windows)
- **Command Prompt / Explorer:** Double-click `run.bat` (activates `.venv\Scripts\activate.bat` and runs `streamlit run app.py`).
- **PowerShell:** Run `.\run.ps1` (executes `.venv\Scripts\streamlit.exe run app.py`).

### Option B: Manual Terminal Commands
```powershell
# 1. Go to project folder
cd d:\AI-Code-Review-Bug-Detection-Assistant-main

# 2. (First-time setup only) Create & activate virtual environment and install dependencies
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 3. Configure Groq API key in .env (optional; static features work without it)
# Copy .env.example to .env and set: GROQ_API_KEY=gsk_...

# 4. Start the Streamlit server
streamlit run app.py
```
- The app opens at **`http://localhost:8501`**.
- Note: `requirements.txt` intentionally pins `tree-sitter==0.21.3` with `tree-sitter-languages==1.10.2` because `tree-sitter >= 0.22` changed the `Language()` constructor signature.

---

## 3. 🔄 FLOW — End-to-End Execution Pipeline (Step-by-Step)

```text
[User Uploads File or Clicks Sample in app.py]
                     │
                     ▼
        Save to uploads/<filename>
                     │
                     ▼
   detect_language(filename) [backend/tree_parser.py]
                     │
        ┌────────────┴────────────┐
        │ Python (.py)            │ Other 8 Languages (Java, C, C++, JS, TS, Go, Rust, Kotlin)
        ▼                         ▼
CodeParser().parse()        TreeParser(lang).extract()  [Tree-sitter]
CodeAnalyzer().analyze()    MultiLanguageAnalyzer().analyze()
ComplexityAnalyzer()        estimate_complexity_generic(loops)
        │                         │
        └────────────┬────────────┘
                     ▼
   Common Engines (All 9 Languages):
   • CodeExplainer().explain()       [backend/explainer.py]
   • BugDetector().detect()          [backend/bug_detector.py]
   • SecurityScanner().scan()        [backend/security_scanner.py]
                     │
                     ▼
   insert_analysis(...) -> code_review.db [database/database.py]
                     │
                     ▼
   Render 7 Interactive Tabs in app.py:
   [1. Dashboard] [2. Static & Bugs] [3. Security] [4. AI Review & Chat]
   [5. Refactor]  [6. Similarity]    [7. Report]
                     │
                     ▼
   Bottom Audit Trail: Searchable SQLite History + Plotly Trend Chart
```

### Module-by-Module Map (Quick Reference for Examiner)
1. **`app.py`** — Entry point, custom dark/light-compatible CSS, sidebar Groq API key configuration, Quick Test Sample buttons, `analyze_file()` orchestrator, 7 tabs, and SQLite audit history section.
2. **`backend/tree_parser.py`** — Maps file extensions (`EXTENSION_LANGUAGE_MAP`) across 9 languages; `TreeParser.extract()` uses `tree_sitter_languages` + `LANGUAGE_NODE_TYPES` to extract functions, classes, imports, loops, conditions, and the raw parse tree.
3. **`backend/parser.py`** — `CodeParser.parse()` uses Python's `ast.walk()` to extract functions, classes, imports, loops, and conditions.
4. **`backend/analyzer.py`** — `CodeAnalyzer.analyze()` runs Python AST checks for unused imports, dangerous `eval()`/`exec()`, missing docstrings, and long functions (>15 statements).
5. **`backend/multi_analyzer.py`** — `MultiLanguageAnalyzer.analyze()` runs regex quality checks on non-Python languages (`TODO`/`FIXME`, `console.log`/`System.out.print`/`printf`/`fmt.Println`, empty `catch {}`, lines >120 chars, files >500 lines).
6. **`backend/complexity.py`** — `ComplexityAnalyzer` computes `max_loop_depth()` and `has_recursion()` for Python (`O(1)`, `O(n)`, `O(n²)`, `O(n^k)`, `O(2^n)`), while `estimate_complexity_generic()` estimates complexity from Tree-sitter loop counts for other languages.
7. **`backend/bug_detector.py`** — `BugDetector.detect()` finds infinite loops (`while True`/`while(1)` with no `break`), literal division by zero, unreachable/dead code after `return`/`break`/`continue`/`raise`/`throw`, duplicate functions/blocks (via MD5 hashes), and unused local variables (Python).
8. **`backend/security_scanner.py`** — `SecurityScanner.scan()` checks 6 patterns across all languages: SQL Injection, Hardcoded Secrets, Unsafe `eval`/`exec`, Weak Hashing (`md5`/`sha1`), Command Injection (`os.system`, `shell=True`, `Runtime.getRuntime().exec`, `popen`), and Insecure Deserialization (`pickle.load`, `yaml.load` without `Loader`).
9. **`backend/explainer.py`** — `CodeExplainer.explain()` produces a local, dependency-free code summary and structural suggestions.
10. **`backend/groq_client.py`** — Shared Groq API wrapper (`DEFAULT_MODEL = "openai/gpt-oss-120b"`). Raises `GroqUnavailableError` cleanly if `GROQ_API_KEY` is missing so static analysis never crashes.
11. **`backend/ai_reviewer.py`** — `AIReviewer.review()` sends up to 6,000 chars of code + static bugs/security findings to Groq in JSON mode and parses `bugs`, `code_smells`, `security_issues`, `performance_suggestions`, and `improvements`.
12. **`backend/chatbot.py`** — `CodeChatBot.ask()` answers questions grounded in up to 8,000 chars of the active file.
13. **`backend/refactorer.py`** — `CodeRefactorer.refactor()` sends up to 8,000 chars of code to Groq, splits refactored code vs explanation via `_split_response()`, and powers the download button.
14. **`backend/similarity.py`** — `SimilarityChecker.compare()` strips `#` and `//` comments + blank lines (`_normalize_lines`), uses `difflib.SequenceMatcher` for similarity percentage, finds matching blocks (≥3 lines), and compares shared functions/classes.
15. **`backend/pdf_report.py`** — `PDFReport.generate()` creates `reports/<filename>.pdf` using ReportLab (`SimpleDocTemplate`).
16. **`database/database.py`** — Manages SQLite `code_review.db` (`analysis_history` table) with automatic lightweight column migration (`PRAGMA table_info`).

---

## 4. 🎬 LIVE DEMO SCRIPT (Guide the Examiner Step-by-Step)

Follow this 5-minute flow during your practical/viva demo:

1. **Show Home & Architecture (30 sec):**
   - Point out the sidebar status badge (`Groq AI Engine: Active` or `Offline`), the 9-language pills, and the Quick Test Samples.
2. **Test Python Bug & Complexity Detection (1 min):**
   - Click **`🐞 buggy.py`**.
   - Show **Tab 1 (Dashboard)**: 5 metric cards + Plotly pie & bar charts + extracted Functions/Classes/Imports.
   - Show **Tab 2 (Static & Bugs)**: Point out infinite loop / division by zero / dead code warnings and Big-O complexity card.
3. **Test Security Scanner (45 sec):**
   - Click **`🔒 insecure.py`**.
   - Open **Tab 3 (Security)**: Show High/Medium/Low severity counts and expand a finding (e.g., SQL Injection, Hardcoded Secret, Command Injection) to show the exact flagged line.
4. **Test Multi-Language Tree-sitter Parsing (45 sec):**
   - Click **`🌐 sample.js`** or **`🐹 sample.go`**.
   - Open **Tab 1 (Dashboard)** and expand **`🌳 Syntax Tree Visualizer (Tree-sitter AST)`** to prove non-Python files are parsed via Tree-sitter CST.
5. **Test AI Review, Chat & Refactoring (1 min):**
   - Open **Tab 4 (AI Review & Chat)** -> Click **`🚀 Run AI Deep Review`** -> Show grounded JSON review -> Ask a question in the Interactive Code Assistant.
   - Open **Tab 5 (Refactor)** -> Click **`✨ Generate AI Refactored Code`** -> Show refactored code + Key Improvements -> Click **`⬇ Download Refactored Code`**.
6. **Test Similarity, PDF & History (1 min):**
   - Open **Tab 6 (Similarity)** -> Upload `samples/buggy_original.py` while `buggy.py` is active to show percentage score, verdict, and matching blocks.
   - Open **Tab 7 (Report)** -> Click **`⬇ Download Complete PDF Report`**.
   - Scroll down to **🗄 Analysis History & Audit Trail** -> Filter by filename and show the SQLite-backed trend graph.

---

## 5. ❓ TOP VIVA & INTERVIEW QUESTIONS (With Answers)

1. **Q: Why did you use both Python `ast` and `Tree-sitter` instead of just regex?**  
   **A:** Regex breaks on nested blocks, comments, and multi-line syntax. Python's built-in `ast` module gives fast, exact structural and control-flow information (like loop nesting depth and unreachable code after `return`) for Python files, while `Tree-sitter` provides real incremental grammar parsers for the other 8 languages (Java, C, C++, JS, TS, Go, Rust, Kotlin) without needing external compilers installed.

2. **Q: Why did you ground the LLM prompt with static analysis results in `AIReviewer`?**  
   **A:** Standalone LLMs can hallucinate non-existent bugs or miss deterministic line-level issues. By passing `static_bugs` and `static_security` from `BugDetector` and `SecurityScanner` into `_build_prompt()` in `backend/ai_reviewer.py`, the model anchors its review in verified findings and adds higher-level semantic insights (code smells, architectural improvements).

3. **Q: What happens if the Groq API key is missing or the internet is down?**  
   **A:** Graceful degradation. `groq_client.is_configured()` checks `GROQ_API_KEY`. If missing, Tabs 1, 2, 3, 6, and 7 (Dashboard, Static & Bugs, Security, Similarity, and PDF Report) continue working 100% locally, while Tabs 4 and 5 show a clear setup prompt instead of crashing.

4. **Q: Why does `CodeChatBot` send source code directly in the prompt instead of using FAISS/embeddings?**  
   **A:** As documented in `backend/chatbot.py`, earlier RAG setups using FAISS + HuggingFace sentence-transformers required heavy `torch`/`transformers` downloads and slow model initialization. Since a single uploaded file fits cleanly within the LLM context window (capped at `MAX_CODE_CHARS = 8000`), direct context grounding gives faster startup, lower memory footprint, and zero offline model-download failures.

5. **Q: Which LLM model is used in the code?**  
   **A:** All AI calls go through `backend/groq_client.py`, which centralizes `DEFAULT_MODEL = "openai/gpt-oss-120b"` on the Groq API (and uses JSON mode `response_format={"type": "json_object"}` for structured review output in `AIReviewer`, and standard text output for `CodeRefactorer` and `CodeChatBot`). Because it is centralized in `DEFAULT_MODEL`, the model can be swapped in one line.

6. **Q: How does your Big-O complexity estimator work?**  
   **A:** In `backend/complexity.py`, for Python it traverses the AST to compute `max_loop_depth()` (`for`/`while` nesting) and checks `has_recursion()` (a function calling its own name). No loops = `O(1)`, 1 loop = `O(n)`, 2 nested loops = `O(n²)`, `k` nested loops = `O(n^k)`, and unreduced recursion = `O(2^n)`. For Tree-sitter languages, `estimate_complexity_generic()` gives a conservative heuristic estimate based on total loop count.

7. **Q: How does the Similarity Checker ignore formatting differences?**  
   **A:** In `backend/similarity.py`, `_normalize_lines()` strips `#` and `//` comments, trims whitespace, and removes blank lines before running `difflib.SequenceMatcher` and extracting matching blocks of 3 or more lines, plus comparing extracted function/class sets.

8. **Q: How is analysis history stored and migrated in SQLite?**  
   **A:** `database/database.py` stores records in `code_review.db` inside the `analysis_history` table (`id, filename, language, functions, classes, imports, warnings, bugs, security_issues, complexity, created_at`). On startup, `create_table()` inspects `PRAGMA table_info(analysis_history)` and automatically runs `ALTER TABLE` if older DB files lack newer columns (`language`, `bugs`, `security_issues`).

9. **Q: How did you fix empty refactored code downloads and markdown fence issues?**  
   **A:** In `backend/refactorer.py`, `_split_response()` uses regex to cleanly separate the code block from the `Explanation:` section and strips opening/closing triple backticks (` ``` `), while `app.py` persists `st.session_state["refactor_result"]` across Streamlit reruns so clicking `⬇ Download Refactored Code` always downloads the actual refactored source.

10. **Q: What are the current limitations and future improvements?**  
    **A:** Current analysis operates on single files (up to ~6,000–8,000 chars sent to AI prompts per call) and static regex/AST heuristics rather than dynamic execution or multi-file call graphs. Future extensions include cross-file repository analysis, GitHub Actions CI/CD PR bots, VS Code extensions, and local offline LLM support via Ollama.
