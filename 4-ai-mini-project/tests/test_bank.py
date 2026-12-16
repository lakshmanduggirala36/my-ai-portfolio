"""Deterministic tests of the real source functions, without invoking the Groq API.

Load only function definitions through AST so Streamlit page setup and API calls
do not execute during a unit test.
"""
import ast
from pathlib import Path
from types import SimpleNamespace

import pandas as pd
import pytest

APP_FILE = Path(__file__).resolve().parents[1] / "bank.py"
APP_DIR = APP_FILE.parent


class StopApp(Exception):
    pass


class FakeStreamlit:
    def __init__(self):
        self.errors = []

    def error(self, message):
        self.errors.append(message)

    def stop(self):
        raise StopApp()


@pytest.fixture
def app(monkeypatch):
    # Extract actual function definitions from bank.py, not a retyped copy.
    source = APP_FILE.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(APP_FILE))
    names = {"load_data", "get_available_slots", "build_customer_context"}
    funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
    assert {f.name for f in funcs} == names
    fake_st = FakeStreamlit()
    namespace = {"pd": pd, "Path": Path, "__file__": str(APP_FILE), "st": fake_st}
    exec(compile(ast.Module(body=funcs, type_ignores=[]), str(APP_FILE), "exec"), namespace)
    return SimpleNamespace(**{name: namespace[name] for name in names}, st=fake_st)


def test_loads_fictional_csv_from_different_working_directory(app, monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    customers, employees = app.load_data()
    assert len(customers) == 2
    assert len(employees) == 2
    assert customers.iloc[0]["Name"] == "Fictional Customer One"


def test_missing_customer_csv_explains_error(app, monkeypatch, tmp_path):
    real_read_csv = pd.read_csv

    def missing_customer(path, *args, **kwargs):
        if str(path).endswith("customers.csv"):
            raise FileNotFoundError(2, "No such file", str(path))
        return real_read_csv(path, *args, **kwargs)

    monkeypatch.setattr(pd, "read_csv", missing_customer)
    with pytest.raises(StopApp):
        app.load_data()
    assert "Could not find" in app.st.errors[-1]


def test_empty_csv_explains_error(app, monkeypatch):
    def empty(*args, **kwargs):
        raise pd.errors.EmptyDataError("empty")
    monkeypatch.setattr(pd, "read_csv", empty)
    with pytest.raises(StopApp):
        app.load_data()
    assert "empty" in app.st.errors[-1].lower()


def test_missing_columns_explains_error(app, monkeypatch):
    real_read_csv = pd.read_csv
    def wrong_columns(path, *args, **kwargs):
        if str(path).endswith("customers.csv"):
            return pd.DataFrame({"Name": ["Fictional Customer"]})
        return real_read_csv(path, *args, **kwargs)
    monkeypatch.setattr(pd, "read_csv", wrong_columns)
    with pytest.raises(StopApp):
        app.load_data()
    assert "required columns" in app.st.errors[-1]


def test_empty_customer_rows_explains_error(app, monkeypatch):
    real_read_csv = pd.read_csv
    def no_rows(path, *args, **kwargs):
        frame = real_read_csv(path, *args, **kwargs)
        if str(path).endswith("customers.csv"):
            return frame.iloc[0:0]
        return frame
    monkeypatch.setattr(pd, "read_csv", no_rows)
    with pytest.raises(StopApp):
        app.load_data()
    assert "no customer records" in app.st.errors[-1].lower()


@pytest.mark.parametrize("values,expected", [
    (["yes", "no", "true", "0"], 2),
    ([" YES ", "True", "1", "false"], 3),
    (["no", "false", "0"], 0),
])
def test_availability_filter(app, values, expected):
    officers = pd.DataFrame({"Available": values})
    assert len(app.get_available_slots(officers)) == expected


def test_context_contains_selected_record_not_phone(app):
    customer = pd.Series({"Name": "Demo", "Balance": 10,
                          "LoanAmount": 0, "CardStatus": "Active",
                          "Transactions": "None", "Phone": "0000000000"})
    context = app.build_customer_context(customer)
    assert context["Name"] == "Demo"
    assert "Phone" not in context
    assert len(context) == 5
