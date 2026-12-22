"""
posting.py - Agentic 2x0, Exercise 03
Generates the 3 job postings in English and Arabic and writes index.html.

Usage:
    python posting.py
"""

import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL    = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL  = "openai/gpt-oss-120b"
TEMPERATURE = 0.5
MAX_TOKENS  = 2000

SCRIPT_DIR       = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "index.html")
JOBS_FILE        = os.path.join(SCRIPT_DIR, "jobs.txt")

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <section class="postings-list">
            <h2>English</h2>
<!-- ENGLISH -->
        </section>
        <section class="postings-list" lang="ar" dir="rtl">
            <h2>العربية</h2>
<!-- ARABIC -->
        </section>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# YOUR PROMPTS
# ============================================================

SYSTEM_PROMPT = """You are an HR recruiter writing a job posting.
Structure, in this order:
1. A title that makes the role sound worth applying for.
2. A company pitch of 2 sentences maximum.
3. A short, scannable list of requirements, including contract, location and start date when the brief gives them.
4. One closing sentence that gives the reader a reason to act.
PRIORITY: Structure and accuracy come before style. Never drop a section and never invent information.
FORMAT: Plain text only. No Markdown, no asterisks, no bold.
Start requirement lines with "- ".
Maximum 180 words. Always finish with a complete closing sentence.
Use only facts from the job brief. Never add a company type, industry, location, remote option, tool name or number that is not written in the brief. The size of the team to lead is not an experience requirement.
In Arabic, write "nice to have" as "يُفضّل"
"English": "LANGUAGE: Write the whole posting in English only.",.
"""

STYLE_REFERENCE = """Imitate the tone of this example. Do not copy its facts.
We're a product team of four, and we're looking for a fifth. In a team this small your work won't disappear into a pile: you'll build things people use, and we'll know it was you.
You don't need to know everything. This is a junior role, and we expect questions."""

USER_PROMPT_TEMPLATE = """Write a job posting for this brief:
{job_brief}"""

LANGUAGE_RULES = {
    "English": "LANGUAGE: Write the whole posting in English.",
    "Arabic": (
        "LANGUAGE: Write the whole posting in Modern Standard Arabic. "
        "Keep the same content, structure and honest, direct voice. "
        "Adapt it naturally, do not translate word for word. "
        "Keep technology names (Python, Docker, Figma, etc.) in English. "
        "This overrides the language of the style example."
    ),
}


# ============================================================
# API key and API call
# ============================================================

def load_env():
    """Load .env from this folder or the parent folder."""
    for folder in (SCRIPT_DIR, os.path.dirname(SCRIPT_DIR)):
        path = os.path.join(folder, ".env")
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        os.environ[key.strip()] = value.strip()
            return
    sys.exit("  [ERROR] .env file not found.")


def call_ai(system_prompt, user_prompt):
    """Send one request. Wait and retry if the rate limit is reached."""
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key or api_key == "your_key_here":
        sys.exit("  [ERROR] GROQ_API_KEY is missing.")

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "reasoning_effort": "low",
    }).encode("utf-8")

    req = urllib.request.Request(GROQ_URL, data=payload, headers={
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "python-urllib/3",
    })

    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=90) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"].strip()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 2:
                print("  Rate limit reached, waiting 60 seconds...")
                time.sleep(60)
                continue
            sys.exit(f"  [ERROR] HTTP {e.code}: {e.read().decode('utf-8')}")
        except OSError:
            sys.exit("  [ERROR] Could not connect to api.groq.com.")


# ============================================================
# Jobs and HTML
# ============================================================

def load_jobs():
    """Read the briefs separated by '---' and skip comment lines."""
    with open(JOBS_FILE, "r", encoding="utf-8") as f:
        content = f.read()
    jobs = []
    for chunk in re.split(r"^---$", content, flags=re.MULTILINE):
        lines = [l for l in chunk.split("\n") if not l.strip().startswith("#")]
        clean = "\n".join(lines).strip()
        if clean:
            jobs.append(clean)
    return jobs


def posting_to_html(text, label):
    """Turn one posting into an HTML block. The first line is the title."""
    lines = [l.strip() for l in text.split("\n")]
    parts = [f'<div class="posting">', f'<div class="posting-number">{label}</div>',
             f"<h3>{html.escape(lines[0])}</h3>"]
    for line in lines[1:]:
        parts.append(f"<p>{html.escape(line)}</p>" if line else "<br>")
    parts.append("</div>")
    return "\n".join(parts)


if __name__ == "__main__":
    load_env()
    jobs = load_jobs()
    labels = {"English": "Position", "Arabic": "الوظيفة"}
    page = HTML_TEMPLATE

    for language, rule in LANGUAGE_RULES.items():
        system = "\n\n".join([SYSTEM_PROMPT.strip(), rule,
                              "Style reference:\n" + STYLE_REFERENCE])
        blocks = []
        for i, job in enumerate(jobs, start=1):
            print(f"  {language}: job {i}/{len(jobs)}...")
            result = call_ai(system, USER_PROMPT_TEMPLATE.format(job_brief=job))
            blocks.append(posting_to_html(result, f"{labels[language]} {i}"))
        page = page.replace(f"<!-- {language.upper()} -->", "\n\n".join(blocks))

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(page)
    print(f"  Done. Open {HTML_OUTPUT_FILE}")