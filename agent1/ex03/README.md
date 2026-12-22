## System Prompt Observations

### Test A: everything in one message
**Message sent:**
You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management..

**Result:**
**Candidate Summary: Alice Martin**

Alice Martin is a marketing professional with 5 years of experience and skills in SEO, copywriting and project management. This mix suggests she could both create search-friendly content and coordinate the work needed to deliver it. She may be a good fit for roles such as Content Marketing Manager, SEO Specialist or Marketing Project Manager.

**To explore at screening**
- Which results can she show, such as organic traffic growth, rankings or conversions?
- What was the size and scope of the projects she led, and did she manage people or budgets?
- Which industries, channels and tools has she worked with?
- What role, salary range and start date is she looking for?
-------------
**Candidate Summary: Alice Martin**

Alice brings 5 years of marketing experience, with skills in SEO, copywriting and project management. She appears able to both produce search-optimized content and manage its delivery, which could suit a Content Marketing Manager, SEO Specialist or Marketing Project Manager role.

**Strengths**
- Her SEO and copywriting skills complement each other well for organic growth and content work.
- Project management suggests she can coordinate timelines and stakeholders.

**To verify at screening**
- What measurable results has she achieved, such as traffic, rankings or conversions?
- What size of projects, budgets or teams has she managed?
- Which industries and tools does she know?
- What are her target role, salary expectations and availability?

**Recommendation:** Invite her to an initial screening call if the open role centres on content or organic marketing. The information provided is too limited to assess seniority or overall fit.
---------------------------------
**Candidate Summary: Alice Martin**

**Profile:** Marketing professional with 5 years of experience.

**Key skills:** SEO, copywriting and project management.

**Assessment:** Alice combines content creation and search optimisation with the ability to organise delivery. She is a potential fit for content marketing, SEO or marketing project roles. Her achievements, industry background, tools and leadership experience aren't stated, so these should be checked before judging her level or fit.

**Next step:** Hold a short screening call and ask for two or three examples of campaigns she led, with measurable results.

### Test B: system prompt + user message
**System prompt:**
You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

**User message:**
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.

**Result:**
Alice Martin is a marketing professional with five years of experience and core skills in SEO, copywriting and project management. She combines search know-how with clear writing to create content, and brings the organizational skills to manage marketing projects.
If this is for a résumé or LinkedIn, I can rewrite it in first person or tailor it to a specific role.
-------------------------
Alice Martin is a marketer with five years of experience and skills in SEO, copywriting and project management. She can help content get found through search, write copy that speaks to its audience and keep marketing projects organized from planning to delivery.
-----------------------------
Alice Martin brings five years of marketing experience, with strengths in SEO, copywriting and project management. She is equipped to plan marketing work, write the content for it and help that content rank in search.

++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
## Format Tests
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fiel

Result:
![the output cv](images\لقطة شاشة 2026-12-21 235753.png)

**Format B — Bullet list:**
System prompt used:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.


Result:
![The output cv](images\لقطة شاشة 2026-12-22 000054.png)

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.


Result:

Here's a CV draft using only the details you gave:

**Sophie Bernard**
Customer Support Manager

**Summary**
Customer support manager with 3 years of experience, skilled in conflict resolution and CRM tools. Fluent in English, with a Bachelor's degree in Business Administration.

**Experience**
Customer Support Manager (3 years)

**Education**
Bachelor in Business Administration

**Skills**
Conflict resolution · CRM tools

**Languages**
English (fluent)

To finish it, send me her contact details, employer name and dates, university and graduation year, the CRM tools she's used, and two or three real things she did or achieved in the role. Is this for a particular job? If so, paste the posting and I'll tailor the CV to it.

**My recommendation to the hiring committee:**
I recommend Format A (labeled fields). Its field names are fixed and predictable, so an ATS can extract each part programmatically, while a bullet list or a single sentence has no stable structure to parse.

### EX 02
## USER_PROMPT_TEMPLATE

In article.py, USER_PROMPT was a fixed text written for one single article, while USER_PROMPT_TEMPLATE contains the {candidate_profile} placeholder that the script replaces automatically with each candidate's profile before the request is sent. This matters because the same template and the same system prompt can be reused for every candidate, so the structure stays identical and no one has to rewrite the prompt by hand for each profile.

### EX 03
## Format Robustness

**Which candidate broke my format:**
Candidate 3 (the "unknown" profile) was the one that tested my format. My ex02 prompt only said to write "Not provided" for a missing field, so with a profile that had no information at all, the card could fill every field with "Not provided", repeat it for each skill, or even invent details to complete the three skill lines.

**How I handled the incomplete profile:**
I added an explicit rule to the system prompt: if the profile contains almost no usable information, keep the same structure, write "Not provided" for the name and role, use a single "• Not provided" line for skills, and set the verdict to "Insufficient information to evaluate this candidate." This way the card keeps the same shape as the others and the AI has no reason to invent anything.

**How I adapted for the prose version (plot twist):**
When Legal banned field names, I could not simply delete the labels, because the whole prompt was built around them. I rewrote the format instructions as three plain sentences (name and role, up to three skills, one verdict), banned labels, bullets, lists and markdown, and rewrote the missing-data rule so that an empty profile produces one plain sentence saying no evaluation is possible.
