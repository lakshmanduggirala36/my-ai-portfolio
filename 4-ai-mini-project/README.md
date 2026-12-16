# Individual AI Mini-Project — Bank Support Bot

**Main implementation:** [bank.py](bank.py) (copy of the unchanged [root implementation](../bank.py)).

## Problem
A basic banking support demonstration needs to answer banking questions using supplied fictional records and let users request a simulated callback with available officers.

## Solution and workflow
1. Streamlit displays the chatbot and a name-selection interface.
2. Pandas loads `customers.csv` and `bank_employees.csv` and checks required columns.
3. The app supplies only the selected customer's record to the Groq model and asks it to answer banking questions.
4. Available employee slots are filtered by Pandas. Callback requests remain in the current Streamlit session only.

## Run locally
Install `python -m pip install streamlit pandas groq`. Prepare **fictional** `customers.csv` and `bank_employees.csv` with the columns described in `bank.py`; the files are not yet in this folder. From this folder, run `python -m streamlit run bank.py`, enter your own Groq API key in the sidebar, and use fictional data.

## Evidence status
See [evidence.md](evidence.md) for test scenarios, sample-input requirements, improvement plan, risks, and items **not verified yet**.

**Security:** Selecting a name is not authentication. This application is only a local educational demo, not a production banking service. Do not use actual banking information.
