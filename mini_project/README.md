# Mini Project — WanderWise AI Travel Itinerary Planner

This folder contains the source code and demonstration dataset copied from the existing repository: [AI-21 Travel Itinerary Planner](https://github.com/lakshmanduggirala36/AI-21-Travel-Itinerary-Planner).

## Project
WanderWise is a Streamlit application using Pandas for CSV loading/filtering and Groq for AI-assisted itinerary generation. The Python code validates returned attraction IDs and planning constraints and calculates costs from dataset values rather than letting the model invent totals.

## Run
From the `mini_project/` directory:
```bash
python -m pip install -r requirements.txt
cp .env.example .env
# Edit .env to enter your own GROQ_API_KEY. Never commit it.
python -m streamlit run app.py
```

Dataset: [data/attractions.csv](data/attractions.csv). Test plan: [test-log.md](test-log.md). **The tests in that log are all marked Not run.** Fees, opening days and durations in the dataset are demonstration values, not verified current travel information.

The original source repository remains available independently; both copies include the same tested validation fix. [Live Streamlit application](https://ai-21-travel-itinerary-planner-6ntc498cltyqwdtkbz3ykx.streamlit.app/) loaded on 17 Dec 2026, but generation failed because the Groq secret is missing. See [actual verification](verification-2026-12-17.md).
