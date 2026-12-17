# Generative AI Student Portfolio — D. Lakshman Sai

**Course:** Computer Science and Engineering (3rd year), Sathyabama Institute of Science and Technology  
**Module:** Generative AI — T.I.M.E. student deliverables  
**GitHub:** [lakshmanduggirala36](https://github.com/lakshmanduggirala36)

## Skills learned and practised
- Python fundamentals: functions, conditions, loops, structured JSON and exception handling.
- Streamlit and pandas: UI development, CSV loading, filtering and computed totals.
- Generative AI: prompt refinement, schema-based responses, Groq API integration and responsible use.
- Testing and debugging: reproduce defects, write regression tests, compare before/after outcomes.
- Productivity and Git/GitHub: summarization, email drafting, slide outlines, version control and documentation.

These are skills explored/practised in the projects, not a claim of independent professional mastery.

## Portfolio sections

| Section | Contents |
|---|---|
| [1-prompt-templates/](1-prompt-templates/) | Five before/after prompts, examples and scored prompt-design rubric |
| [2-ai-coding/](2-ai-coding/) | AI-written validation patch and regression tests; genuine bank CSV bug evidence |
| [3-productivity/](3-productivity/) | Project summary, submission email draft, six-slide outline |
| [4-ai-mini-project/](4-ai-mini-project/) | **Bank Support Bot** AI mini-project, `bank.py` source and evidence checklist |
| [5-reflection.md](5-reflection.md) | Reflection draft for personal review |

## Individual AI mini-project — Bank Support Bot
The [Bank Support Bot](4-ai-mini-project/) uses Streamlit, Pandas and Groq to provide educational banking support with fictional CSV data and session-only simulated callback requests. The [app source](4-ai-mini-project/bank.py) is copied from the unchanged original [bank.py](bank.py). This is not a deployed banking service: selecting a customer's name does not authenticate them. See [evidence.md](4-ai-mini-project/evidence.md) for the test plan, risks, and remaining evidence.

## Separate mini project — WanderWise AI Travel Itinerary Planner
The [mini_project/](mini_project/) folder contains a copy of [AI-21 Travel Itinerary Planner](https://github.com/lakshmanduggirala36/AI-21-Travel-Itinerary-Planner), including `app.py`, `requirements.txt`, `data/attractions.csv`, offline regression tests and `test-log.md`.

The separate travel planner repository and this copy include the same minimal validation fix. Its sample attraction fees and opening schedules are demonstration values, not verified live travel facts.

**Live WanderWise app:** [Open deployed Streamlit application](https://ai-21-travel-itinerary-planner-6ntc498cltyqwdtkbz3ykx.streamlit.app/) — startup verified on 17 Dec 2026. AI generation is blocked by a missing secret.

## Submission and testing status
The Bank Support Bot mini-project now includes [actual isolated local test evidence](4-ai-mini-project/test-results.md): a reproduced pre-fix CSV path failure and **9/9 function-level tests passing** after the path correction. This does **not** verify a complete Streamlit/Groq run. On 17 Dec, the bank path bug was independently rechecked at function level. WanderWise regression tests passed 10/10 after the AI-assisted fix (8/10 before). Its live UI loaded but generation failed due to missing GROQ_API_KEY. Prompt design scores are documented; independent output-quality experiments and personal reflection review remain outstanding.

**Never commit an API key or real financial customer data.**
