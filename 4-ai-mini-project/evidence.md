# Bank Support Bot — Individual AI Mini-Project Evidence

## Problem
A fictional banking customer needs a basic interface to ask account questions and submit a simulated callback request.

## AI workflow
The [Bank Support Bot implementation](bank.py) creates a customer context from CSV data, sends the banking-only `BANKING_INSTRUCTIONS` and that context to Groq, and displays a model response. Python/Pandas filters employee availability and simulated callback requests are stored only in Streamlit session state.

## Prompts
The real system instruction is the `BANKING_INSTRUCTIONS` constant in [bank.py](bank.py). It instructs the model not to request PINs/OTPs or invent account information. Prompt compliance and live response quality have **not** been verified with Groq.

## Code and actual testing
The mini-project contains the corrected [bank.py](bank.py), fictional [customers.csv](customers.csv), fictional [bank_employees.csv](bank_employees.csv), and [automated test script](tests/test_bank.py).

See **[actual test results and before/after fix](test-results.md)**. On 2026-12-16, an isolated local reproduction of the original CSV path bug failed (1 expected failure); correcting the path and retesting produced **9 passed / 0 failed** on function-level tests.

## Demo / sample input and output
An executed local test supplied **Fictional Customer One** and **Fictional Customer Two** via CSV. The loader returned 2 customer records and 2 employee records; the customer-context unit test excluded the `Phone` field. These are **programmatic sample inputs/outputs**, not a recorded Groq chat response. A real Streamlit demo and an actual AI response are still outstanding.

## Improvement documented
Previously the app assumed the current working directory contained the data files. The updated app loads the files relative to the script directory with `pathlib.Path`; a repeated isolated test then passed. See [test-results.md](test-results.md) for exact scope and counts.

## Responsible AI
Selecting a customer name is not authentication; use fictional sample records only and never deploy this demo as a real banking system. No API keys belong in source control. A model can hallucinate financial information even when instructed not to; verify content independently.

## Pending end-to-end evidence
- Launch the complete Streamlit app and record one genuine customer question and actual Groq answer.
- Test a complete simulated callback through the UI.
- Verify the GitHub Actions run on the actual checked-in source; currently no run was returned.
