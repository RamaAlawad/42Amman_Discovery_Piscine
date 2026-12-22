# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->


## Chosen Approach
 
Without a system prompt (Test A), the same request produced three different structures in three runs: a paragraph with a question list, a summary with strengths and a recommendation, and a labeled-fields layout, each with a different length. With the system prompt (Test B), all three outputs were short plain-text paragraphs of two sentences, with no headings, bullets, or opinions. The system prompt turns the format into a fixed rule instead of a choice the AI makes each time, which is what makes it possible to process many profiles and still get the same structure for every candidate

## Chosen Format

**System prompt:**
 
```
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.
```
 
**Why:** Labeled fields with consistent names are the easiest format for an ATS to extract programmatically.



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
