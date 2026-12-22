# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

### EX 00
## Chosen Approach
 
Without a system prompt (Test A), the same request produced three different structures in three runs: a paragraph with a question list, a summary with strengths and a recommendation, and a labeled-fields layout, each with a different length. With the system prompt (Test B), all three outputs were short plain-text paragraphs of two sentences, with no headings, bullets, or opinions. The system prompt turns the format into a fixed rule instead of a choice the AI makes each time, which is what makes it possible to process many profiles and still get the same structure for every candidate
### EX 01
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


### EX 02
## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

## First Card Prompts
 
**System prompt:**
 
```
You are an HR recruiter at a tech company that uses ATS software.
For every candidate, respond with exactly these lines, in this order:
 
NAME: [candidate full name]
ROLE: [current or last role]
SKILLS:
• [skill 1]
• [skill 2]
• [skill 3]
VERDICT: [one sentence recruiter verdict]
 
Rules:
- Use at most 3 skills, one per line, each starting with the • symbol.
- Output plain text only. No markdown, no bold, no dashes or asterisks.
- Never add greetings, opinions, or any text outside these lines.
- Use only information present in the profile. Never invent details.
- If a field is missing or says "unknown", write "Not provided" for it.
```
 
**User prompt template:**
 
```
Here is the candidate profile to summarize:
 
{candidate_profile}
 
Write a structured summary following the format defined in your instructions.
```
 
**What would happen without the system prompt:**
Without it, the AI would decide the structure by itself, so the output could be a paragraph, a list, or a summary with a greeting and opinions, and it would change from one run to another. The page expects one line per field, so the card would display unevenly and an ATS could not extract the name, role and skills reliably.
 
---
 
## Robustness Rules
 
1. Always tell the AI what to do when information is missing. If you don't, it will fill the gap by inventing details, and one made-up skill in an HR file is a real problem.
2. Test your prompt on the worst input, not the best one. A prompt that works on a complete profile can still break on an empty one, so run it on the strangest case before trusting it.
3. Fix the prompt, never the output. If one card comes out wrong, change the rule that allowed it, because editing the result by hand will not help the n

### EX 03
## Format Robustness
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**3 rules for writing a robust system prompt:**
---

## Robustness Rules

1. Always tell the AI what to do when information is missing. If you don't, it will fill the gap by inventing details, and one made-up skill in an HR file is a real problem.
2. Test your prompt on the worst input, not the best one. A prompt that works on a complete profile can still break on an empty one, so run it on the strangest case before trusting it.
3. Fix the prompt, never the output. If one card comes out wrong, change the rule that allowed it, because editing the result by hand will not help the next 46 candidates.

