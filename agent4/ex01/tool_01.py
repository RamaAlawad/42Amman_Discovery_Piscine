"""
tool_01.py
----------
Job Application Email Writer

Collects a job post and the user's background, generates a tailored
application email, and injects the result into dashboard/index.html.
"""

import os
import re
import sys
import json
import html
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 2000

HTML_OUTPUT_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dashboard", "index.html")
TOOL_SECTION = "TOOL_01_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
    ]

    filepath = next((path for path in candidates if os.path.exists(path)), None)

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Create a .env file and add your GROQ_API_KEY.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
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
        print("  Add your real Groq API key to .env.")
        print("  Get a key at: https://console.groq.com")
        print()
        sys.exit(1)

    return key


# ============================================================
# Multi-line input
# ============================================================

def get_multiline_input(prompt: str) -> str:
    print()
    print(f"  {prompt}")
    print("  Enter your text below. Type END on its own line when finished.")
    print()

    lines = []

    while True:
        try:
            line = input()
        except EOFError:
            break

        if line == "END":
            break

        lines.append(line)

    return "\n".join(lines).strip()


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

    request = urllib.request.Request(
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
        with urllib.request.urlopen(request, timeout=60) as response:
            data = json.loads(response.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()

    except urllib.error.HTTPError as error:
        status = error.code
        body = error.read().decode("utf-8", errors="replace")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Check that your GROQ_API_KEY is valid.")
        elif status == 429:
            print()
            print("  [ERROR] Rate limit reached (HTTP 429).")
            print("  Wait a moment and try again.")
        else:
            print()
            print(f"  [ERROR] API request failed (HTTP {status}).")
            print(f"  Details: {body}")

        print()
        sys.exit(1)

    except (urllib.error.URLError, TimeoutError, OSError) as error:
        print()
        print("  [ERROR] Could not connect to the Groq API.")
        print(f"  Details: {error}")
        print()
        sys.exit(1)

    except (KeyError, IndexError, TypeError, json.JSONDecodeError) as error:
        print()
        print("  [ERROR] The API returned an unexpected response.")
        print(f"  Details: {error}")
        print()
        sys.exit(1)

    print("  Response received.")
    print()
    return content


# ============================================================
# Inject output into dashboard
# ============================================================

def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    if not os.path.exists(HTML_OUTPUT_FILE):
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print("  Make sure the dashboard folder exists next to this script.")
        print()
        sys.exit(1)

    with open(HTML_OUTPUT_FILE, "r", encoding="utf-8") as file:
        page_html = file.read()

    pattern = re.compile(
        rf"{re.escape(start_tag)}.*?{re.escape(end_tag)}",
        flags=re.DOTALL,
    )

    if not pattern.search(page_html):
        print()
        print(f"  [ERROR] Could not find both markers for {TOOL_SECTION}.")
        print(f"  Expected: {start_tag} and {end_tag}")
        print()
        sys.exit(1)

    # Escape model output before placing it inside HTML.
    escaped_output = html.escape(content, quote=True)
    formatted_output = "\n".join(
        f"        <p>{line}</p>" if line else ""
        for line in escaped_output.splitlines()
    )

    replacement = (
        f"{start_tag}\n"
        f"{formatted_output}\n"
        f"{end_tag}"
    )

    # Use a function replacement so backslashes in generated content
    # are treated literally by re.sub.
    updated_html = pattern.sub(lambda match: replacement, page_html, count=1)

    with open(HTML_OUTPUT_FILE, "w", encoding="utf-8") as file:
        file.write(updated_html)

    print(f"  Output injected into '{HTML_OUTPUT_FILE}'.")


# ============================================================
# Prompts
# ============================================================

SYSTEM_PROMPT = """
You are a professional job application email writer.

Your task is to write a tailored job application email using only the
information supplied by the user: the full job post and the user's
relevant background.

Follow every rule below:

1. The output must contain a subject line followed by the email.
2. The email body must be between 90 and 130 words.
3. Use professional, confident, and simple English.
4. Tailor the email to the specific role and employer using relevant
   requirements and details from the job post.
5. Mention only skills, education, experience, projects, achievements,
   numbers, and certificates explicitly present in the user's background.
6. Never invent, assume, exaggerate, or add skills, experience, numbers,
   qualifications, projects, or certificates.
7. Do not claim that the user has experience with a tool, technology,
   or responsibility unless it appears in the supplied background.
8. If the job post specifies an exact subject line or subject-line format,
   use it exactly.
9. Do not use clichés such as "I am writing to express my interest".
10. Keep the message clear, relevant, concise, and natural.
11. Do not include commentary, explanations, alternatives, or notes
    outside the subject line and email.
12. If a detail is missing, do not fabricate it. Use a neutral greeting
    and a suitable sign-off. Do not invent a recipient's name.
13. Preserve the factual meaning of the user's background.
- Use the same verbs and level of involvement as in the user's background. Do not upgrade "supported" or "debugged" to "built" or "integrated".
- Do not add tools or methods that are not written in the background.
- If the job post asks for a DM, write a short message of 50-80 words with no subject line. This overrides the email format and length.
Return only the completed email, starting with:
Subject: ...
- Write plain text only. Do not use markdown symbols such as ** or #.

"""


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    job_post = get_multiline_input("Paste the full job post:")
    if not job_post:
        print()
        print("  [ERROR] The job post cannot be empty. Stopping without an API call.")
        print()
        sys.exit(1)

    background = get_multiline_input("Paste your relevant background (skills, education, projects):")
    if not background:
        print()
        print("  [ERROR] Your background cannot be empty. Stopping without an API call.")
        print()
        sys.exit(1)

    user_prompt = f"""
Write a tailored job application email based on the following two inputs.

JOB POST:
{job_post}

USER BACKGROUND:
{background}

Follow all instructions in the system prompt. Return only the subject line
and the email.
"""

    load_env()
    result = call_ai(SYSTEM_PROMPT, user_prompt)

    print(result)
    inject_into_dashboard(result)
