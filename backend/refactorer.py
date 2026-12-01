"""
Day 17 - AI Refactoring

Generates AI-suggested refactorings that improve readability,
maintainability and performance without changing behavior. Returns
both the refactored code and a plain-language explanation of what
changed and why.
"""

import re

from backend import groq_client

MAX_CODE_CHARS = 8000

SYSTEM_PROMPT = (
    "You are a senior software engineer specializing in refactoring. "
    "Improve the given code's readability, maintainability and performance "
    "WITHOUT changing its external behavior. "
    "Respond with exactly two sections in this format, nothing else: "
    "a fenced code block with the refactored code, followed by a section "
    "titled 'Explanation:' listing the key changes as short bullet points."
)


class CodeRefactorer:

    def __init__(self, filepath, language="python"):
        self.filepath = filepath
        self.language = language

    def refactor(self):
        with open(self.filepath, "r", encoding="utf-8", errors="ignore") as f:
            code = f.read()

        if not groq_client.is_configured():
            return {
                "available": False,
                "message": (
                    "AI refactoring is disabled because GROQ_API_KEY is not "
                    "configured. Add a free Groq API key to .env to enable this."
                ),
                "refactored_code": None,
                "explanation": None,
            }

        truncated = code[:MAX_CODE_CHARS]
        truncated_note = "\n\n[...truncated...]" if len(code) > MAX_CODE_CHARS else ""

        prompt = f"""Refactor this {self.language} code for readability,
maintainability and performance, keeping behavior identical:

```{self.language}
{truncated}{truncated_note}
```"""

        try:
            raw = groq_client.chat(prompt, system=SYSTEM_PROMPT, temperature=0.2, max_tokens=3500)
            refactored_code, explanation = self._split_response(raw)
            return {
                "available": True,
                "message": None,
                "refactored_code": refactored_code,
                "explanation": explanation,
            }
        except Exception as e:
            return {
                "available": False,
                "message": f"AI refactoring request failed: {e}",
                "refactored_code": None,
                "explanation": None,
            }

    @staticmethod
    def _split_response(raw):
        raw = (raw or "").strip()
        if not raw:
            return "", "No response received from the AI model."

        # Look for explanation section header
        exp_pattern = re.compile(
            r'(?:^|\n)(?:#{1,4}\s*|---\s*\n+|(?:\*\*|__))?(?:Explanation|Key Improvements|Key Changes|Changes Made|Refactoring Changes|Summary of Changes)[\s:*_–-]*\n+(.*)',
            re.IGNORECASE | re.DOTALL,
        )
        exp_match = exp_pattern.search(raw)

        if exp_match:
            explanation = exp_match.group(1).strip()
            code_part = raw[:exp_match.start()].strip()
        else:
            # Check if there is a closing ``` followed by text
            last_fence = raw.rfind("```")
            first_fence = raw.find("```")
            if last_fence > first_fence and last_fence != -1:
                first_line_end = raw.find("\n", first_fence)
                code_part = raw[first_line_end + 1:last_fence].strip()
                explanation = raw[last_fence + 3:].strip() or "Code refactored for improved readability and structure."
            else:
                code_part = raw
                explanation = "Code refactored for improved readability and structure."

        # Clean code part:
        # 1. Strip trailing markdown fences and hr lines
        code_clean = re.sub(r"\n?```[\s\n-]*$", "", code_part).strip()
        code_clean = re.sub(r"\n?---+\s*$", "", code_clean).strip()
        # 2. Strip opening markdown fence
        code_clean = re.sub(r"^```[a-zA-Z0-9_+-]*\s*\n?", "", code_clean).strip()

        return code_clean, explanation
