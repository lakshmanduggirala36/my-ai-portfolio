# AI-assisted code and reproducible bug fixes — 17 Dec 2026

ChatGPT assisted with inspecting the real downloaded Python code, generating a minimal patch and creating offline regression tests. The existing bank implementation and prior test record are preserved.

## Travel planner: invalid AI day structures accepted
**Original:** `place_ids = day.get("place_ids", []) if isinstance(day, dict) else []` silently treated a null day and missing place_ids as valid empty days.

**AI-written patch (applied in app.py):**
```python
if not isinstance(day, dict):
    errors.append(f"Day {day_number}: expected an object.")
    continue
place_ids = day.get("place_ids")
if not isinstance(place_ids, list):
    errors.append(f"Day {day_number}: place_ids must be a list.")
    continue
```

**Actual before/after:** ChatGPT ran the same 10 deterministic tests against downloaded original and fixed source, extracting only helper functions with AST. Before: 8 passed, 2 failed; after: 10 passed, 0 failed. Syntax compilation passed. [AI-generated test code](../mini_project/tests/test_validation.py), [patched application](../mini_project/app.py), [detailed test evidence](../mini_project/verification-2026-12-17.md). Run from mini_project: `python -m unittest discover -s tests -v`.

## Bank bot: CSV path bug rechecked
A targeted 17 Dec 2026 offline reproduction extracted load_data from the original root bank.py and the fixed mini-project copy, with pandas and a stub Streamlit error/stop handler, and switched to a temporary working directory. Actual original: "Could not find the required file: customers.csv". Actual corrected copy: loaded 2 fictional customers and 2 officers. See [earlier test record](../4-ai-mini-project/test-results.md) for the 16 Dec function-level test scope; the entire nine-test suite was not rerun in this review.

Neither offline test proves a live Groq integration. The public travel UI loaded but live generation reported a missing Groq API key; no model reply was obtained.
