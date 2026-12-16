# Generative AI Student Portfolio — D. Lakshman Sai

**Course:** Computer Science and Engineering (3rd year), Sathyabama Institute of Science and Technology  
**Module:** Generative AI — T.I.M.E. student deliverables  
**GitHub:** [lakshmanduggirala36](https://github.com/lakshmanduggirala36)

## Skills explored
Python, Streamlit, Pandas, Groq API integration, prompt engineering, CSV validation, debugging, README documentation, responsible AI and Git/GitHub.

## Portfolio sections

| Section | Contents |
|---|---|
| [1-prompt-templates/](1-prompt-templates/) | Five weak/improved prompt templates (measured results pending) |
| [2-ai-coding/](2-ai-coding/) | Bank Support Bot code review, identified issue and proposed correction (verification pending) |
| [3-productivity/](3-productivity/) | Summary, draft email, slide outline and verification notes |
| [4-ai-mini-project/](4-ai-mini-project/) | **Bank Support Bot** AI mini-project, `bank.py` source and evidence checklist |
| [5-reflection.md](5-reflection.md) | Reflection draft for personal review |

## Individual AI mini-project — Bank Support Bot
The [Bank Support Bot](4-ai-mini-project/) uses Streamlit, Pandas and Groq to provide educational banking support with fictional CSV data and session-only simulated callback requests. The [app source](4-ai-mini-project/bank.py) is copied from the unchanged original [bank.py](bank.py). This is not a deployed banking service: selecting a customer's name does not authenticate them. See [evidence.md](4-ai-mini-project/evidence.md) for the test plan, risks, and remaining evidence.

## Separate mini project — WanderWise AI Travel Itinerary Planner
The [mini_project/](mini_project/) folder contains a copy of [AI-21 Travel Itinerary Planner](https://github.com/lakshmanduggirala36/AI-21-Travel-Itinerary-Planner), including `app.py`, `requirements.txt`, `data/attractions.csv`, templates and `test-log.md`.

The original travel planner repository remains unchanged. Its sample attraction fees and opening schedules are demonstration values, not verified live travel facts.

## Submission and testing status
The Bank Support Bot mini-project now includes [actual isolated local test evidence](4-ai-mini-project/test-results.md): a reproduced pre-fix CSV path failure and **9/9 function-level tests passing** after the path correction. This does **not** verify a complete Streamlit/Groq run. Still needed: record a genuine live AI response and UI demo, obtain a GitHub Actions run, measure before/after prompt results and personalize the reflection. The separate WanderWise test log remains unexecuted.

**Never commit an API key or real financial customer data.**
