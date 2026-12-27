# Job Finder

## Task Name
Job Finder

## Context
I search for AI and data jobs every week. Reading many posts to find the suitable ones takes a lot of time.

## Input
A search keyword and my skills and experience level. Job posts are fetched from the Remotive API.

## Expected Output
Up to 5 jobs, each with title, company, allowed location, one sentence on why it fits, what is missing, and the job link. Max 250 words. Credit Remotive as the source.

## Constraints
- Use only jobs returned by the API; never invent jobs or links.
- Never assume skills I did not mention.
- Skip senior roles and locations that exclude me.
- If nothing fits, say so.

## Example
**Input:** keyword: python. Skills: Python, machine learning, fresh graduate, based in UAE.
**Ideal output:**
1. Junior ML Engineer, ExampleCo (Worldwide)
Fits: asks for Python and ML basics.
Missing: Docker.
Link: <URL from API>
Source: Remotive
-------------------
## Tool 02

**Prompt used to generate tool_02.py:**
(الصقي هنا الـ prompt الذي ولّدتِ به tool_02.py بنصه)

**How this prompt differed from the one you wrote in Exercise 01 and why:**
This prompt was more detailed: it defined the data source, what to send to the AI, error handling and the dashboard path. I did this because Tool 01 first failed to find the dashboard. After testing, I also fixed the "Missing" line and removed markdown symbols.

**How this tool complements the first one in your daily life:**
Tool 02 finds remote jobs and shows what I am missing for each one. Then I use Tool 01 to write a message for the job I choose.