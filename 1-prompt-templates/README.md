# Five Prompt Templates

These are **draft templates**, not a record of executed experiments. Do not report a measured result until you have tested each prompt on the same input and recorded the outcomes.

| # | Task | Original weak prompt | Improved prompt | Measured result |
|---|---|---|---|---|
| 1 | Itinerary | "Make a trip plan." | "Using ONLY the supplied attractions CSV, propose a 2-day Chennai plan using existing attraction IDs; return JSON and do not invent fees or opening hours." | Not measured |
| 2 | Bank FAQ | "Answer the customer." | "Only answer banking questions using the selected fictional customer's supplied context. Never request a PIN, password or OTP; escalate unknowns." | Not measured |
| 3 | Python debugging | "Fix my app." | "Identify a reproducible defect in this Streamlit code; quote the failing section, describe cause, supply a minimal patch and propose edge-case tests." | Not measured |
| 4 | Summarization | "Summarize this." | "Summarize only the supplied project README in 5 bullet points. Separate confirmed functionality from planned features; do not claim tests were run." | Not measured |
| 5 | Submission email | "Write an email." | "Write a professional submission email under 100 words linking the GitHub portfolio and accurately identifying outstanding test evidence." | Not measured |

## How to measure
For each pair, run the same representative input, save both outputs, score accuracy, format compliance and usefulness on a defined rubric, then report the actual before-and-after results here. No before/after improvement is claimed yet.
