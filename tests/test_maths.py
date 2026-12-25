"""Mathematical properties of every function, and the values shared with R and Kotlin."""

import csv
from pathlib import Path

import pytest

import youthmoney as ys

ROOT = Path(__file__).resolve().parents[1]


def test_loan_is_repaid_exactly():
    pay, balance = ys.emi(5e6, 0.0925, 240), 5e6
    for _ in range(240):
        balance = balance * (1 + 0.0925 / 12) - pay
    assert balance == pytest.approx(0, abs=0.01)
    assert ys.max_loan(pay, 0.0925, 240) == pytest.approx(5e6)
    assert ys.emi(1200, 0, 12) == 100


def test_sip_matches_month_by_month_sum():
    g, total = 1.1 ** (1 / 12), 0.0
    for _ in range(240):
        total = (total + 5000) * g
    assert ys.sip_value(5000, 0.1, 240) == pytest.approx(total)
    assert ys.sip_value(5000, 0, 240) == 1_200_000
    assert ys.sip_value(5000, 1e-9, 240) == pytest.approx(1_200_000, rel=1e-6)


def test_expected_result():
    results = [2.0] * 3 + [-1.0] * 7
    assert ys.expected_result(0.7, 2, 1) == pytest.approx(sum(results) / 10)


@pytest.mark.parametrize("call", [
    lambda: ys.emi(1, 0.1, 0),
    lambda: ys.sip_value(1, -1, 5),
    lambda: ys.expected_result(2, 1, 1),
])
def test_impossible_input_is_refused(call):
    with pytest.raises(ValueError):
        call()


def test_reference_values():
    functions = {
        "emi": lambda a, b, c: ys.emi(a, b, c),
        "max_loan": lambda a, b, c: ys.max_loan(a, b, c),
        "sip_value": lambda a, b, c: ys.sip_value(a, b, c),
        "expected_result": lambda a, b, c: ys.expected_result(a, b, c),
    }
    with open(ROOT / "results" / "reference.csv", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))
    assert {r["function"] for r in rows} == set(functions)
    for r in rows:
        got = functions[r["function"]](*map(float, r["arguments"].split()))
        assert got == pytest.approx(float(r["value"]), rel=1e-9, abs=1e-9)
