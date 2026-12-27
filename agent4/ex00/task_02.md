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