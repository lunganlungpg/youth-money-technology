# Youth money and technology 2026–2027

[![tests](https://github.com/lunganlungpg/youth-money-technology/actions/workflows/tests.yml/badge.svg)](https://github.com/lunganlungpg/youth-money-technology/actions/workflows/tests.yml)

How young people save, borrow, invest and protect themselves online in 2026–2027, in India and the world, with the mathematics behind loans, saving and speculation.

![Left: 87.7% of traders lose 1.47 lakh rupees on average, 12.3% win 1.22 lakh. Right: the EMI rises with the interest rate](figures/futures_options.svg)

*Left: the area below the line is far larger than the area above, so the average trader lost ₹1.17 lakh in a year. Right: when the average home-loan rate rose from 8.50% to 9.25% in 2026, the monthly payment rose by 5.5%.*

## In short

| figure | check |
| --- | --- |
| 88.5% of Indian traders under 30 lost money in futures and options | confirmed |
| Home-loan payments take 70% of income in Mumbai and 23% in Ahmedabad | updated |
| 66% of US Gen Z are saving, and 42% live from paycheck to paycheck | confirmed |
| Household debt in India is 47.8% of GDP | updated |
| 64% of adults worldwide met a scam in the past year, 9% lost money | corrected |

Of the 30 figures in [`data/claims.csv`](data/claims.csv), 16 were confirmed, 2 were corrected, 3 were updated and 9 were not checked.

## Read

- **[Text](docs/survey.md)**: the full text with 52 sources
- **[Methods](docs/methods.md)**: the mathematics, step by step
- **[Corrections](docs/corrections.md)**: what was changed and why
- **[Interactive page](docs/index.html)**: search the figures and try the two calculators (download the file and open it in a browser)

## Use the code

Python 3.11 or later, no other packages needed.

```bash
git clone https://github.com/lunganlungpg/youth-money-technology.git
cd youth-money-technology
pip install -e .
```

```python
import youthmoney as ys

print(f"EMI: {ys.emi(50e5, 0.0925, 240):,.0f} rupees a month")

print(f"5,000 a month for 20 years at 8%: {ys.sip_value(5000, 0.08, 240) / 1e5:.1f} lakh")

print(f"average trader: {ys.expected_result(0.877, 1.22, 1.47):.2f} lakh a year")
```

```text
EMI: 45,793 rupees a month
5,000 a month for 20 years at 8%: 28.6 lakh
average trader: -1.14 lakh a year
```

| file | contents |
| --- | --- |
| [`money.py`](src/youthmoney/money.py) | EMI, monthly saving, average result |
| [`claims.py`](src/youthmoney/claims.py) | reads the table of figures |

The same functions exist in [R](R/functions.R) and [Kotlin](kotlin/src/main/kotlin/youthmoney). All are tested against [the same values](results/reference.csv).

```mermaid
flowchart LR
    T[Text] --> C[data/claims.csv]
    C --> P[Python package]
    P --> K[results/checks.csv]
    P --> F[figures]
    P --> W[docs/index.html]
    P --> V[results/reference.csv]
    V --> R[R]
    V --> J[Kotlin]
```

## Reproduce

```bash
pip install -r requirements.txt && pip install -e ".[dev]"
python scripts/make_results.py    # results and page data
python scripts/make_figures.py
pytest
Rscript R/check.R                 # base R only
cd kotlin && ./gradlew test run   # Java 17 or later
```

To add a figure, add a line to `data/claims.csv` and run the first two scripts again.

## Good to know

This is a desk survey: nobody was interviewed for it. Many figures come from companies with something to sell, and 9 key figures were not checked. Nothing here is financial or medical advice.

## Citation and licence

Cite with [`CITATION.cff`](CITATION.cff). Released under the [MIT licence](LICENSE). The figures quoted belong to the sources named next to them.
