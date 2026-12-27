# Job Application Email Writer

## Task Name
Job Application Email Writer

## Context
I apply to AI and data jobs, and each one needs a tailored email. I do this whenever I find a suitable job post.

## Input
1. The full text of the job post.
2. My relevant skills, education and projects.

## Expected Output
A subject line followed by an email of 90-130 words. Professional, confident and simple English.

## Constraints
- Never invent skills, experience, numbers or certificates.
- Mention only information found in my input.
- If the job post requires a specific subject line, use it exactly.
- Do not use clichés such as "I am writing to express my interest".

## Example
**Input:**
Job: Junior AI Engineer. Requirements: Python, machine learning.
My background: AI graduate. Skills: Python, machine learning.

**Ideal output:**
Subject: Application for Junior AI Engineer

Dear Hiring Team,

I am an AI graduate applying for the Junior AI Engineer role. My skills in Python and machine learning match the core requirements in your post. I would welcome the chance to discuss how I can contribute to your team while continuing to grow as an engineer. My CV is attached for your review.

Thank you for your time.

Best regards,
[Name]


## Tool 01

**Prompt used to generate tool_01.py:**
Based on the attached template and SKILLS.md, write tool_01.py.
- Ask for two multi-line inputs: first the job post, then my background. Each one ends with a line containing only END.
- If either input is empty, print an error and stop without calling the API.
- Put all SKILLS.md constraints in SYSTEM_PROMPT.
- Use model openai/gpt-oss-120b and MAX_TOKENS 2000.
- Inject the output into dashboard/index.html between the TOOL_01_OUTPUT_START and TOOL_01_OUTPUT_END comments.
- Escape the output with html.escape, and use a function as the re.sub replacement.
- Use only the Python standard library.

**What you had to fix and how many iterations it took:**
3 iterations. The first version generated the script. Then I fixed the dashboard path. Then I added rules to stop exaggeration and to write a short DM when the post asks for it.

**Why this tool is useful for you specifically:**
I apply to many AI jobs, and writing each message takes time. This tool gives me a tailored draft that I only need to check and send.
------------------------
## Dashboard

**Prompt used to generate the dashboard design:**
Redesign the attached index.html and style.css.
- Name: MY NAME
- Tagline: "My toolkit finds AI jobs that match my skills and drafts my applications."
- SKILLS.md collection with 6 items, each with a one-line description:
  Journalist: writes press briefings.
  HR Recruiter: creates consistent job postings.
  Communications: writes announcements in one voice.
  Sales: drafts personalized outreach emails.
  Job Application Email Writer: tailors application messages to a job post.
  Job Finder: finds remote jobs that match my skills.
- Keep the two tool cards, and keep the four TOOL_0X_OUTPUT comment markers exactly as they are.
- Clean, modern, responsive, one accent color, readable long text and links.
Return both files in full.

**Final reflection:**
This week I built AI tools for four fictional roles and then two tools for my own job search. My toolkit writes application messages and finds remote jobs that match my skills. What surprised me was that the first version exaggerated my experience, even though the instructions said not to invent anything. I learned that constraints must be precise and that I should always check the output. I also learned that an agent combines instructions, data, an AI call and an action. I plan to use Job Finder to search for jobs and the writer to draft my messages, and I will review each one before sending it.