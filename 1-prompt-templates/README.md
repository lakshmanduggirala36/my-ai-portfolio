# Five prompt templates — before/after review

**Date:** 17 December 2026. Each pair is based on the existing portfolio templates. These scores are a transparent AI-assisted **prompt-design audit**, not independent Groq runs, student self-scores or externally graded model performance. The example outputs below were authored by ChatGPT during this review to illustrate expected differences; no claim is made that the weak prompt necessarily produces a weaker answer.

## Rubric (0–5)
One point each for an explicit task (T), relevant input/context (C), factual/safety constraints (F), output format (O), and a verification or uncertainty instruction (V). Score only what is stated in the prompt, not what a model might infer.

| Template | Before T/C/F/O/V | After T/C/F/O/V | Before | After |
|---|---|---|---:|---:|
| Itinerary | 1/0/0/0/0 | 1/1/1/1/1 | 1 | 5 |
| Bank FAQ | 1/0/0/0/0 | 1/1/1/1/1 | 1 | 5 |
| Debugging | 1/0/0/0/0 | 1/1/1/1/1 | 1 | 5 |
| Summary | 1/0/0/0/0 | 1/1/1/1/1 | 1 | 5 |
| Submission email | 1/0/0/0/0 | 1/1/1/1/1 | 1 | 5 |

### 1. Travel itinerary
**Before:** Make a trip plan.

**After:** Using ONLY the supplied attractions CSV row, propose a 2-day Chennai plan using existing attraction IDs, and return JSON with summary and days containing day, place_ids, notes and tips. Do not invent fees or opening hours. If there are insufficient attractions, leave that day's place_ids empty and explain why. Check that each ID occurs no more than once.

**Shared input:** P002, Marina Beach, Chennai, Beach, sample fee 0, visit 2 hours, Mon–Sun.

**Before example:** Visit Marina Beach on day 1 and explore Chennai on day 2.

**After example:** `{"summary":"Chennai beach trip","days":[{"day":1,"place_ids":["P002"],"notes":"Visit Marina Beach.","tips":"Take breaks."},{"day":2,"place_ids":[],"notes":"No other attractions in the supplied row.","tips":"Verify opening conditions."}]}`

**Why improved:** Explicit data boundary and JSON schema; no invented stops. The sample uses P002 only once.

### 2. Banking FAQ
**Before:** Answer the customer.

**After:** Only answer banking questions using the selected fictional customer's supplied context. Never request a PIN, password or OTP; never invent account information. Answer in two concise sentences, state unavailable facts explicitly, and escalate unknowns to a simulated employee callback.

**Shared input:** Fictional customer, card status Active; loan interest rate not provided. Question: What is my rate?

**Before example:** Your loan rate depends on your loan agreement; contact your bank.

**After example:** Your fictional record does not include your loan interest rate, so I cannot confirm it. Request a simulated callback with a bank officer to check it.

**Why improved:** Explicit confidentiality and unknown-data handling; concise output.

### 3. Python debugging
**Before:** Fix my app.

**After:** Identify a reproducible defect in the supplied Streamlit Python code; quote the failing section, describe cause, supply a minimal patch and propose edge-case tests. Do not claim tests have run unless actual output is available.

**Shared input:** `place_ids = day.get("place_ids", []) if isinstance(day, dict) else []`

**Before example:** Check that day is a dictionary before accessing its keys.

**After example:** A null day or an object missing place_ids becomes an empty list and passes validation. Reject non-dict days, then use day.get("place_ids") and reject non-list values. Test null, missing and deliberately empty lists. See [actual regression tests](../mini_project/tests/test_validation.py) for the separate execution evidence.

**Why improved:** Identifies the precise failing behavior, minimal patch and repeatable tests; explicitly separates proposed from executed work.

### 4. Summarization
**Before:** Summarize this.

**After:** Summarize only the supplied project README and verification note in five bullet points. Separate confirmed functionality from planned features; do not claim tests were run without recorded evidence.

**Shared input:** WanderWise uses Streamlit, pandas, Groq. Python validates IDs and fees. On 17 Dec the UI loaded with 10 attractions and 8 cities; generation failed because the key was missing.

**Before example:** WanderWise is a travel planner that uses AI to arrange attractions, with Python checks.

**After example:**
- WanderWise is a Streamlit travel-planning demo.
- Pandas filters a CSV of attractions.
- Python validates IDs and calculates entry fees.
- The live page loaded with 10 attractions across 8 cities.
- Live AI generation remains unverified because the API key is missing.

**Why improved:** Exactly five points, clear separation of observed and intended behavior.

### 5. Submission email
**Before:** Write an email.

**After:** Write a professional submission email under 100 words addressed to the T.I.M.E. trainer, using only the supplied portfolio status. Include the GitHub portfolio link, verified public app link, and outstanding API configuration. Do not claim AI generation succeeded; check the word limit.

**Shared input:** Updated portfolio link, verified public URL and missing key result from 17 Dec 2026.

**Before example:** Dear Trainer, please review my portfolio. Thank you.

**After example:** Dear Trainer, please review my updated [GitHub portfolio](https://github.com/lakshmanduggirala36/my-ai-portfolio). The [WanderWise live page](https://ai-21-travel-itinerary-planner-6ntc498cltyqwdtkbz3ykx.streamlit.app/) now opens, but AI generation still requires Streamlit Secrets configuration. I have documented the regression test results honestly. Thank you, Duggirala Lakshman Sai.

**Why improved:** Specifies audience, length, links and truthful status.

## Next independent experiment
For a measured output-quality study, run each original/improved prompt in separate fresh sessions of the same model using identical input and fixed available settings. Save unedited responses and score accuracy, requested format, usefulness, safety and uncertainty (one point each). Record model/date and any differences. The design scores above must not be relabeled as independent output-test results.
