"""Recompute results/ (consistency checks, reference values for R and Kotlin) and the page data.

    python scripts/make_results.py
"""

import csv
import json
import re
from pathlib import Path

import youthmoney as ys

ROOT = Path(__file__).resolve().parents[1]
C = ys.load_claims()


def v(key):
    return ys.value(C, key)


def checks():
    """Rows: check, worked out, reported, unit, reading."""
    traders = v("fo_total") * 1e7 / (-v("fo_mean") * 1e5) / 1e5  # crore, lakh, lakh people
    mean = ys.expected_result(v("fo_loss") / 100, 1.22, 1.47)
    aum = (v("mf_aum") / v("mf_aum_2021")) ** (12 / 68) - 1
    rise = ys.emi(1, 0.0925, 240) / ys.emi(1, 0.085, 240) - 1
    return [
        ("Futures and options traders, from total and average loss", f"{traders:.1f}", "78.6",
         "lakh traders", "agrees"),
        ("Average result from winners (+1.22) and losers (−1.47)", f"{mean:.2f}",
         f"{v('fo_mean'):.2f}", "₹ lakh", "agrees within rounding"),
        ("Yearly growth of mutual fund assets, March 2021 to November 2026", f"{100 * aum:.1f}",
         "", "%", "new money and market gains together"),
        ("Rise of the EMI when the rate goes from 8.50% to 9.25%", f"{100 * rise:.1f}", "", "%",
         "loan over 20 years"),
        ("Average UPI payment", f"{v('upi_value') * 1e12 / (v('upi_count') * 1e9):,.0f}", "", "₹",
         "derived"),
        ("Loss for each cybercrime complaint",
         f"{v('cyber_loss') * 1e7 / (v('cyber_cases') * 1e5):,.0f}", "", "₹", "derived"),
        ("Cybercrime complaints that became an FIR",
         f"{100 * v('cyber_fir') / (v('cyber_cases') * 1e5):.1f}", "", "%", "derived"),
    ]


def reference():
    """Rows: function, arguments separated by spaces, value."""
    rows = []

    def add(name, args, result):
        rows.append((name, " ".join(repr(float(x)) for x in args), repr(float(result))))

    add("emi", (5000000.0, 0.0925, 240), ys.emi(5000000.0, 0.0925, 240))
    add("emi", (5000000.0, 0.085, 240), ys.emi(5000000.0, 0.085, 240))
    add("emi", (1200, 0, 12), ys.emi(1200, 0, 12))
    add("max_loan", (40000, 0.0925, 240), ys.max_loan(40000, 0.0925, 240))
    add("sip_value", (5000, 0.1, 240), ys.sip_value(5000, 0.1, 240))
    add("sip_value", (5000, 0, 240), ys.sip_value(5000, 0, 240))
    add("sip_value", (5000, -0.05, 60), ys.sip_value(5000, -0.05, 60))
    add("expected_result", (0.877, 1.22, 1.47), ys.expected_result(0.877, 1.22, 1.47))
    return rows


def write(name, header, rows):
    path = ROOT / "results" / name
    with open(path, "w", encoding="utf-8", newline="") as handle:
        out = csv.writer(handle, lineterminator="\n")
        out.writerow(header)
        out.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def embed():
    """Put the claims into docs/index.html, which must work as a single file."""
    keep = ("id", "topic", "region", "group", "metric", "value", "low", "high", "unit", "period",
            "n", "source", "check", "check_url", "note")
    data = [{k: r[k] for k in keep if r[k] not in ("", None)} for r in C.values()]
    text = ",\n".join(json.dumps(d, ensure_ascii=False) for d in data).replace("</", "<\\/")
    path = ROOT / "docs" / "index.html"
    page = path.read_text(encoding="utf-8")
    page, found = re.subn(r"/\*claims\*/.*?/\*end\*/", lambda _: f"/*claims*/[{text}]/*end*/", page,
                          count=1, flags=re.S)
    if not found:
        raise SystemExit("docs/index.html has no place for the claims")
    path.write_text(page, encoding="utf-8")
    print(f"docs/index.html: {len(data)} claims")


if __name__ == "__main__":
    write("checks.csv", ("check", "worked_out", "reported", "unit", "reading"), checks())
    write("reference.csv", ("function", "arguments", "value"), reference())
    embed()
