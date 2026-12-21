# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->
## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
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

**Test B result (with system prompt):**
Alice Martin is a marketing professional with five years of experience and core skills in SEO, copywriting and project management. She combines search know-how with clear writing to create content, and brings the organizational skills to manage marketing projects.
If this is for a résumé or LinkedIn, I can rewrite it in first person or tailor it to a specific role.
-------------------------
Alice Martin is a marketer with five years of experience and skills in SEO, copywriting and project management. She can help content get found through search, write copy that speaks to its audience and keep marketing projects organized from planning to delivery.
-----------------------------
Alice Martin brings five years of marketing experience, with strengths in SEO, copywriting and project management. She is equipped to plan marketing work, write the content for it and help that content rank in search.

**Why the system prompt approach is more reliable:**
The output when there is a system prompt is strict and does not change it's format.
---

## Chosen Approach
 
Without a system prompt (Test A), the same request produced three different structures in three runs: a paragraph with a question list, a summary with strengths and a recommendation, and a labeled-fields layout, each with a different length. With the system prompt (Test B), all three outputs were short plain-text paragraphs of two sentences, with no headings, bullets, or opinions. The system prompt turns the format into a fixed rule instead of a choice the AI makes each time, which is what makes it possible to process many profiles and still get the same structure for every candidate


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
(paste here)

**Format C — One-line verdict:**
System prompt used:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by a colon and your reason.


Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)