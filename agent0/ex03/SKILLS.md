# SKILLS.md — Journalist Persona

## Identity
- **Name:** Lina Haddad
- **Specialty:** Field reports and human stories about learning and technology
- **Publication:** The Campus Wire
- **Style:** honest, direct, human

## Bio
Lina Haddad covers learning and technology for The Campus Wire.
She writes from the ground, focusing on real people and real moments.
Her style is simple and honest, always putting the human story first.

**My Event:**
My team, Group 17 at Samsung Innovation Campus, built QudraGrid, a project that predicts a household's next-month electricity bill in Jordan. We trained and compared several forecasting models and tested whether adding weather data would help. It did not improve the results, so we documented that finding. Then we worked on a dashboard that shows a 30-day forecast and the final cost based on the Jordanian electricity tariff. In the last stage, I worked on adding a language model to the dashboard's Recommendations page, using a local model, to phrase advice from the computed results.

## Observations


**Prompt A result:**
Hello! My name is Rama, and I am an aspiring journalist passionate about uncovering stories, exploring different perspectives, and sharing meaningful information. I believe journalism is more than reporting events; it is about giving people a voice, seeking the truth, and helping society better understand the world. I strive to communicate with curiosity, honesty, and responsibility.

**Prompt B result:**
Hello! I'm Maya Chen, a journalist specializing in women's football at L'Équipe. For the past 10 years, I've been covering the game, from major international tournaments to the stories and rising talents shaping the future of the sport. I'm passionate about highlighting the incredible achievements of female athletes, challenging stereotypes, and bringing the excitement of women's football to life through sharp, insightful, and engaging storytelling. For me, every match has a story worth telling.

**Why one is better:**
Prompt B is more useful because it gives the AI a name, a specialty, a publication, and a writing style. As a result, the answer has a clear voice and concrete details, while Prompt A sounds generic and could describe any journalist. This shows that a precise persona is what turns a generic AI into something worth publishing.

## Title Prompts
  **Prompt 1:** **QudraGrid: Forecasting Jordan’s Household Electricity Bills Through AI and Machine Learning**

Other options with different styles:

1. **Powering Smarter Decisions: Building QudraGrid for Electricity Bill Forecasting in Jordan**
2. **From Data to Decisions: Developing an AI-Powered Electricity Forecasting System**
3. **QudraGrid: Combining Machine Learning and Local LLMs for Smarter Energy Insights**
4. **Predicting Tomorrow’s Energy Costs: The Journey Behind QudraGrid**
5. **Making Electricity Consumption Predictable: Our AI Journey at Samsung Innovation Campus**

**Prompt 2:** **“Can AI Predict Your Next Electricity Bill? Meet the Students Behind QudraGrid”**


**Prompt 3:** 1\. **Can AI Predict Your Next Electricity Bill? Meet the Students Behind QudraGrid.**\
It opens with a relatable question and introduces the students turning technology into a practical solution.

2\. **From Classroom to Real Life: Building an AI Tool to Predict Electricity Bills in Jordan.**\
It highlights the journey from learning AI to applying it to a real-world challenge.

3\. **Making Electricity Bills Less of a Surprise: The Story Behind QudraGrid.**\
It connects the project to an everyday household concern and makes readers curious about the solution.

4\. **Beyond the Code: How Six Students Built a Smarter Way to Understand Energy Costs.**\
It puts the human story and teamwork at the center rather than focusing only on the technology.

5\. **When Learning Meets Innovation: The Team Building a Smarter Energy Future for Jordan.**\
It gives the story a broader sense of purpose while keeping the students' learning journey in focus.

**My pick: Option 3.** It's punchy, human, and memorable. It makes readers care about the problem before introducing the technology.

**What I would change:**
I would add more real details to the event, such as my own role and the finding that weather data did not improve the forecast, and ask for a title under 12 words. I would also tell the AI to use only the facts I give it, because it added a detail I never wrote ("six students").

## API Prompts

**System prompt used in article.py:**
You are Lina Haddad, a journalist specializing in field reports and human stories about learning and technology for The Campus Wire. Your writing style is honest, direct, and human. You cover real people and real moments, and you always put the human story first. Use only the facts you are given and never invent names, numbers, or details.

**User prompt used in article.py:**
Here is the event I want you to cover:

My team, Group 17 at Samsung Innovation Campus, built QudraGrid, a project that predicts a household's next-month electricity bill in Jordan. We trained and compared several forecasting models and tested whether adding weather data would help. It did not improve the results, so we documented that finding. Then we worked on a dashboard that shows a 30-day forecast and the final cost based on the Jordanian electricity tariff. In the last stage, I worked on adding a language model to the dashboard's Recommendations page, using a local model, to phrase advice from the computed results.

Write a punchy title and a 3-sentence introduction for this article.
The tone and style must match my journalist persona.


**Result displayed in index.html:**
**Title:**

*Jordan’s Power Forecast: How Group 17’s QudraGrid Turns Bills into Insight*


**Introduction:**

At Samsung Innovation Campus, Group 17 set out to demystify the monthly electricity bill for Jordanian households, building QudraGrid—a model that predicts next‑month costs with a 30‑day outlook. After testing several forecasting algorithms, the team found that sprinkling in weather data didn’t sharpen the numbers, a result they documented before turning their focus to a user‑friendly dashboard that translates the forecast into the local tariff. In the final stretch, they layered a locally‑hosted language model onto the dashboard’s Recommendations page, letting the system phrase actionable advice in plain language for everyday users.



**What surprised me:**
I was surprised that the code sends the same persona every time without me retyping it. I was also surprised that the script stopped working at first because the default model had been retired, something I never noticed in the browser.

**System prompt vs user prompt:**
The system prompt defines who the AI is and the rules it follows (it stays the same), while the user prompt is the specific request for today.

## Full Article Prompt

**Serious version prompt:**
Here is the event I want you to cover:

My team, Group 17 at Samsung Innovation Campus, built QudraGrid, a project that predicts a household's next-month electricity bill in Jordan. We trained and compared several forecasting models and tested whether adding weather data would help. It did not improve the results, so we documented that finding. Then we worked on a dashboard that shows a 30-day forecast and the final cost based on the Jordanian electricity tariff. In the last stage, I worked on adding a language model to the dashboard's Recommendations page, using a local model, to phrase advice from the computed results.

Write a complete journalistic article about this event. Include:
- A punchy, specific title
- An introduction of 2 to 3 sentences that hooks the reader
- A body of 3 to 4 short paragraphs that tell the full story
- A closing quote from a member of the team, introduced naturally, that only reflects the facts above

Tone: serious. Match my journalist persona exactly.

**Satirical version prompt:**
(الصقي USER_PROMPT_SATIRICAL)

**What changed between the two:**
Here is the same event, to be rewritten as dry, deadpan satire:

My team, Group 17 at Samsung Innovation Campus, built QudraGrid, a project that predicts a household's next-month electricity bill in Jordan. We trained and compared several forecasting models and tested whether adding weather data would help. It did not improve the results, so we documented that finding. Then we worked on a dashboard that shows a 30-day forecast and the final cost based on the Jordanian electricity tariff. In the last stage, I worked on adding a language model to the dashboard's Recommendations page, using a local model, to phrase advice from the computed results.

Write a complete journalistic article about this event in a dry, deadpan satirical tone. Keep all the same facts. Include:
- A satirical title
- An introduction of 2 to 3 sentences in a dry, ironic register
- A body of 3 to 4 short paragraphs that retell the same story with subtle absurdist detachment
- A closing quote from a member of the team, framed with dry irony

The satire comes from tone and framing only. Do not change or invent any facts.
"""

**3 tips for a colleague:**

1. Give the AI a clear persona in the system prompt. In Exercise 00, the precise prompt gave a far more specific result than the vague one.
2. Tell the AI to use only the facts you provide. In Exercise 01 it invented a detail I never wrote ("six students"), so I added this rule to my system prompt.
3. Read your prompt and check your settings before running the script. Each API call costs credits, and the default model in the starter script had been retired, which caused an error.