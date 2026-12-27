"""
tool_02.py
----------
Job Finder for Agentic 4x0 - fetches remote jobs from Remotive,
filters them against the user's background using Groq, and injects
the formatted result into dashboard/index.html.
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 3000

REMOTIVE_API_URL = "https://remotive.com/api/remote-jobs"
REMOTIVE_LIMIT = 15

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE = os.path.join(SCRIPT_DIR, "dashboard", "index.html")
TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    parent_dir = os.path.dirname(SCRIPT_DIR)
    candidates = [
        os.path.join(SCRIPT_DIR, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = next((c for c in candidates if os.path.exists(c)), None)
    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get("GROQ_API_KEY", "").strip()
    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Input helpers
# ============================================================

def get_background_input() -> str:
    print("  Enter your background (skills, experience level, location). End with a line containing only END:")
    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "END":
            break
        lines.append(line)
    return "\n".join(lines).strip()


def strip_html_tags(text: str) -> str:
    no_tags = re.sub(r"<[^>]+>", " ", text or "")
    unescaped = html.unescape(no_tags)
    return re.sub(r"\s+", " ", unescaped).strip()


# ============================================================
# Fetch jobs from Remotive
# ============================================================

def fetch_jobs(keyword: str) -> list[dict]:
    encoded_keyword = urllib.parse.quote(keyword)
    url = f"{REMOTIVE_API_URL}?search={encoded_keyword}&limit={REMOTIVE_LIMIT}"

    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Agentic4x0-JobFinder/1.0 (+https://remotive.com)",
            "Accept": "application/json",
        },
    )

    print()
    print(f"  Fetching jobs from Remotive for '{keyword}'...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            raw = resp.read().decode("utf-8")
            payload = json.loads(raw)
    except urllib.error.HTTPError as e:
        print()
        print(f"  [ERROR] Remotive API returned HTTP {e.code}.")
        print()
        sys.exit(1)
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as e:
        print()
        print("  [ERROR] Failed to fetch jobs from Remotive.")
        print(f"  Details: {e}")
        print()
        sys.exit(1)

    jobs = payload.get("jobs", [])
    if not isinstance(jobs, list):
        print()
        print("  [ERROR] Unexpected response format from Remotive API.")
        print()
        sys.exit(1)

    cleaned_jobs = []
    for job in jobs:
        cleaned_jobs.append({
            "title": (job.get("title") or "").strip(),
            "company": (job.get("company_name") or "").strip(),
            "location": (job.get("candidate_required_location") or "").strip(),
            "url": (job.get("url") or "").strip(),
            "description": strip_html_tags(job.get("description") or "")[:1500],
        })

    return cleaned_jobs


# ============================================================
# Call the AI
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    api_key = get_api_key()

    payload = json.dumps({
        "model": GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user", "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode("utf-8", errors="replace")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
        sys.exit(1)
    except (urllib.error.URLError, OSError, json.JSONDecodeError) as e:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print(f"  Details: {e}")
        print()
        sys.exit(1)

    print("  Response received.")
    print()
    return content


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print("  Make sure the dashboard/ folder is in the same folder as tool_02.py.")
        print()
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as f:
        html_content = f.read()

    if start_tag not in html_content or end_tag not in html_content:
        print()
        print(f"  [ERROR] Markers '{start_tag}' / '{end_tag}' not found in {HTML_OUTPUT_FILE}.")
        print()
        sys.exit(1)

    formatted_lines = [
        f"        <p>{html.escape(line.strip())}</p>"
        for line in content.splitlines()
        if line.strip()
    ]
    formatted_block = "\n".join(formatted_lines)

    def replace_section(_match: re.Match) -> str:
        if formatted_block:
            return f"{start_tag}\n{formatted_block}\n        {end_tag}"
        return f"{start_tag}\n        {end_tag}"

    pattern = re.compile(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        flags=re.DOTALL,
    )
    new_html = pattern.sub(replace_section, html_content, count=1)

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(new_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Prompts
# ============================================================

SYSTEM_PROMPT = """
You are a strict Job Finder assistant. Follow all of these rules without exception:
- Return up to 5 suitable jobs from the provided API data only.
- For each job, include: title, company, allowed location, one sentence on why it fits, what is missing, and the job link.
- Keep the total response to at most 250 words.
- Credit Remotive as the source.
- Use only jobs returned by the API; never invent jobs or links.
- Never assume skills or qualifications the user did not mention.
- Skip senior roles and locations that exclude the user.
- If nothing fits, clearly say so.
- "Missing" must list only skills that the job post asks for and my background does not include. If there are none, write "Nothing major". Never list things the job does not require.
- Write plain text only. Do not use markdown symbols such as ** or #.
""".strip()


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    keyword = input("Enter search keyword: ").strip()
    background = get_background_input()

    if not keyword:
        print()
        print("  [ERROR] Search keyword cannot be empty.")
        print()
        sys.exit(1)

    if not background:
        print()
        print("  [ERROR] Background cannot be empty.")
        print()
        sys.exit(1)

    jobs = fetch_jobs(keyword)
    if not jobs:
        print()
        print(f"  [INFO] No jobs found on Remotive for '{keyword}'.")
        print()
        sys.exit(0)

    user_prompt = f"""
Search keyword: {keyword}

Candidate background:
{background}

Jobs from Remotive API (JSON):
{json.dumps(jobs, ensure_ascii=False, indent=2)}
""".strip()

    result = call_ai(SYSTEM_PROMPT, user_prompt)
    print(result)
    inject_into_dashboard(result)