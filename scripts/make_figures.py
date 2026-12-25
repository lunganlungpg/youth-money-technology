"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

import csv
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthmoney as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE = "#257de0", "#e0601f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def housing():
    with open(ROOT / "data" / "housing.csv", encoding="utf-8") as handle:
        rows = [(r["city"], float(r["emi_share_of_income"])) for r in csv.DictReader(handle)][::-1]
    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    ax.barh([r[0] for r in rows], [r[1] for r in rows], 0.62,
            color=[ORANGE if r[1] > 50 else BLUE for r in rows])
    for i, r in enumerate(rows):
        ax.text(r[1] + 1, i, f"{r[1]:.0f}%", va="center", fontsize=8.5)
    ax.axvline(50, color=INK, lw=1, ls=(0, (4, 2)))
    ax.text(50.8, 0.1, "above 50%, banks\nrarely lend", fontsize=8, color=MUTED, va="center")
    ax.set(xlim=(0, 80), xlabel="Home-loan EMI as a share of household income (%), H1 2026")
    ax.tick_params(axis="y", colors=INK, length=0)
    ax.grid(axis="y", visible=False)
    save(fig, "housing")


def futures_options():
    fig, (a, b) = plt.subplots(1, 2, figsize=(7.6, 3.0), width_ratios=(1.5, 1))
    lose = C["fo_loss"]["value"]
    a.bar([lose / 2], [-1.47], lose, color=ORANGE, edgecolor="white")
    a.bar([lose + (100 - lose) / 2], [1.22], 100 - lose, color=BLUE, edgecolor="white")
    a.text(lose / 2, -0.75, f"{lose:.1f}% lose\n1.47 lakh on average", ha="center", va="center",
           fontsize=8.5, color="white")
    a.text(lose - 2, 0.6, f"{100 - lose:.1f}% win\n1.22 lakh on average", ha="right", va="center",
           fontsize=8.5)
    a.axhline(0, color=INK, lw=0.8)
    a.set(title="(a) Futures and options, India, FY26", xlabel="Traders (%)",
          ylabel="Net result (₹ lakh a year)", xlim=(0, 100), ylim=(-1.7, 1.5))
    rates = [6 + 0.1 * i for i in range(81)]
    b.plot(rates, [ys.emi(50e5, r / 100, 240) / 1000 for r in rates], color=BLUE)
    for r in (8.5, 9.25):
        pay = ys.emi(50e5, r / 100, 240) / 1000
        b.plot(r, pay, "o", color=INK, ms=6, mec="white", mew=1)
        b.annotate(f"{r}%: {pay:.1f}", (r, pay), (6, -12), textcoords="offset points", fontsize=8.5)
    b.set(title="(b) Loan of ₹50 lakh, 20 years", xlabel="Interest rate (%)",
          ylabel="EMI (₹ thousand a month)", xlim=(6, 14))
    save(fig, "futures_options")


if __name__ == "__main__":
    futures_options()
    housing()
