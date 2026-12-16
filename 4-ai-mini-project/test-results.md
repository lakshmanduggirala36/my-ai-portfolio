# Actual local test record — Bank Support Bot

**Run date:** 2026-12-16  
**Execution:** Python 3.13, pytest, pandas, isolated local workspace  
**Scope:** The `load_data`, `get_available_slots`, and `build_customer_context` function bodies copied from and matched to the GitHub `4-ai-mini-project/bank.py` implementation. The local workspace contained just these functions and the same fictional CSV fixture contents; the full Streamlit application and Groq API were **not** executed. The same test logic was committed as [tests/test_bank.py](tests/test_bank.py).

## Before/after improvement

**Bug:** Originally `pd.read_csv("customers.csv")` and `pd.read_csv("bank_employees.csv")` depended on the process's current working directory, so running the app from another folder could not find its CSV files.

**Change applied to `4-ai-mini-project/bank.py`:**

```python
from pathlib import Path
customers = pd.read_csv(Path(__file__).resolve().parent / "customers.csv")
employees = pd.read_csv(Path(__file__).resolve().parent / "bank_employees.csv")
```

Two **fictional**, non-sensitive sample CSV fixtures were also added in this folder. The root-level `bank.py` was preserved unmodified.

**Before-fix reproduction:** Running `test_loads_fictional_csv_from_different_working_directory` against the original relative-path function produced `FileNotFoundError: customers.csv`; **0 passed, 1 failed**. This was an intentional failure to prove the bug.

**After-fix retest:** Ran `python -m pytest -q 4-ai-mini-project/tests` in the local isolated workspace with the corrected functions. Actual result: **9 passed, 0 failed**.

## Cases included in the nine passing tests

1. Load two fictional customer records and two officer records from another working directory.
2. Explain a missing customer CSV.
3. Explain an empty CSV file.
4. Explain missing required columns.
5. Explain a CSV with no customer rows.
6. Filter availability values `yes/no/true/0` correctly.
7. Filter availability values with mixed case and whitespace correctly.
8. Handle no available officers.
9. Exclude the phone number when assembling selected customer context.

## Limitations and next verification

- **GitHub Actions:** The workflow file is in `.github/workflows/portfolio-tests.yml`, but the repository's Actions API returned **zero workflow runs** at the time of this check. The GitHub-hosted test result is **unverified**.
- **Live AI/API:** No Groq key was available in this test environment; no model response or chat quality was verified.
- **UI/E2E:** No live Streamlit callback flow or browser interaction was tested.
- **Independence:** Local tests used code-equivalent, isolated function definitions rather than downloading and executing the entire GitHub repository due to network restrictions in the execution environment. A future GitHub Actions pass would validate the checked-in code directly.

**Reproduce on your computer:** `python -m pip install pandas pytest` then `python -m pytest -q 4-ai-mini-project/tests` from the repository root.
