# AI-Assisted Coding: Issue, fix and verification

## Source
The original [bank.py](../bank.py) is preserved. Its copy in [4-ai-mini-project/bank.py](../4-ai-mini-project/bank.py) is used for the individual AI mini-project.

## Actual bug
The app loaded `customers.csv` and `bank_employees.csv` using simple relative paths. Launching the app from another working directory could cause `FileNotFoundError`.

## Fix applied
Updated the *copied* `4-ai-mini-project/bank.py` to resolve both CSV paths relative to `Path(__file__).resolve().parent`. Added two fictional CSV datasets alongside it. The root original `bank.py` remains unchanged.

## Real local reproduction and test
A targeted pre-fix test using the original function logic **failed** as expected when the current working directory differed from the script directory: `FileNotFoundError: customers.csv`.

After the fix, **9 of 9 isolated Python function-level tests passed**, with **0 failures**, on 2026-12-16. These tests covered CSV loading and validation, employee availability and customer-context construction.

See [test-results.md](../4-ai-mini-project/test-results.md) for the test cases, environment, execution limitations and honest before/after evidence. The actual test program is [tests/test_bank.py](../4-ai-mini-project/tests/test_bank.py). This does **not** prove that the entire Streamlit app or Groq integration works.

## Additional verified AI-assisted coding work
See [AI-written patch and reproducible regression evidence](ai-coding-evidence.md) for the travel planner and independent bank path recheck on 17 December 2026.
