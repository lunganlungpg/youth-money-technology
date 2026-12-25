# Methods

How the numbers were tested, with the assumptions behind each formula. The code is in [`src/youthmoney`](../src/youthmoney). The interactive page uses the same formulas.

1. [What a loan costs](#1-what-a-loan-costs)
2. [What saving can grow to](#2-what-saving-can-grow-to)
3. [What the average trader gets](#3-what-the-average-trader-gets)
4. [Do the numbers agree?](#4-do-the-numbers-agree)
5. [Limits](#5-limits)

## 1. What a loan costs

A loan $`L`$ at a yearly rate $`R`$, repaid in $`n`$ equal monthly payments with $`i = R/12`$, costs

```math
\mathrm{EMI} = \frac{L \, i}{1 - (1+i)^{-n}}
```

a month. The average home-loan rate in India rose from 8.50% to 9.25% in 2026. For ₹50 lakh over 20 years, that is ₹45,793 instead of ₹43,391 a month, 5.5% more. Read backwards, a payment $`E`$ can repay a loan of at most $`E \, (1 - (1+i)^{-n}) / i`$.

![EMI as a share of income in eight cities](../figures/housing.svg)

*Knight Frank, first half of 2026 ([source](https://www.angelone.in/news/economy/ahmedabad-leads-home-affordability-rankings-as-mmr-and-ncr-remain-above-emi-threshold), [Delhi NCR](https://www.siasat.com/hyderabad-is-the-third-most-expensive-housing-market-in-india-3501474/amp/)). In December, Mumbai was at 70%, Delhi NCR at 69% and Bengaluru at 38%.*

## 2. What saving can grow to

Saving $`S`$ at the start of each month for $`n`$ months, at a constant yearly return $`r`$ and with $`g = (1+r)^{1/12}`$, gives

```math
V = S \, g \, \frac{g^n - 1}{g - 1}.
```

With inflation $`f`$, the value after $`t`$ years in today's money is $`V / (1+f)^t`$. ₹5,000 a month for 20 years at 8% grows to ₹28.6 lakh, but with 6% inflation that buys only what ₹8.9 lakh buys today, less than the ₹12 lakh paid in. Real returns also change every year and can be negative.

## 3. What the average trader gets

If a share $`q`$ loses $`l`$ on average and the others gain $`w`$ on average, the average result for everyone is

```math
(1-q) \, w - q \, l .
```

In futures and options, 87.7% of individual traders in India lost ₹1.47 lakh on average in the financial year 2026, and the others gained ₹1.22 lakh ([report](https://www.businesstoday.in/markets/story/rs91685-cr-lost-88-of-individual-traders-lost-money-in-fy26-options-drove-92-of-losses-550474-2026-08-21)). This gives ₹−1.14 lakh. SEBI reports ₹−1.17 lakh, the same within rounding.

![Winners and losers, and EMI by interest rate](../figures/futures_options.svg)

A lottery-like chance of a gain does not help if the average is negative: with more trades, the result of most people moves towards that average.

## 4. Do the numbers agree?

Total loss divided by average loss must give the number of traders: ₹91,685 crore / ₹1.17 lakh = 78.4 lakh, and 78.6 lakh were reported. All checks are in [`results/checks.csv`](../results/checks.csv).

## 5. Limits

- This is a **desk survey**. It collects what others published. Nobody was interviewed for it.
- Many figures come from companies that sell something related. The source is always named.
- Most reports do not publish their data, so weights, question wording and response rates could not be looked at.
- Star counts and licences of software in the text change quickly and were not checked.
- **Nothing here is financial advice.** The formulas assume constant rates, which do not exist in real life.
