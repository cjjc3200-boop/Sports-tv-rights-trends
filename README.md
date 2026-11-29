# Sports TV Rights Trends

Charts sports-league TV deal values by year and extends the observed total to **2040**.

![Sports TV rights by league, projected to 2040](charts/tv_rights.png)

## What it shows

The chart makes the *shape* of the rights market visible. Annual value climbs steeply as the NFL and NBA deals phase in, peaks at about **$19.3B a year in 2025–2027**, then steps down as older deals expire before the next cycle is signed. The right-hand drop is not a collapse in the market — it is the gap between signed deals, where no contract is on the books yet.

Current annual values in the dataset: **NFL $10B**, **NBA $6.9B**, **MLB $1.7B**, **NHL $0.6B**.

Deals are recorded by the calendar year each contract's first and last seasons start, so an 11-year deal covers 11 years in the data (for example, NBA 2025–26 through 2035–36 is stored as 2025–2035).

## How deals are spread across their years

A TV deal is a lump sum paid over a span of years. To get an **annual value**, the script spreads the total evenly across every year the deal runs:

```
annual_value = total_value_billions / (end_year - start_year + 1)
```

Those annual values stack — when leagues overlap, that year's total is their sum.

> **Headline totals differ from annual values.** A "$10B deal" is usually the *whole* contract, not per year. This script always converts to annual so leagues are comparable.

Two details that make the chart honest:

- **The solid total stops at the last signed year.** Drawing it out to 2040 would show a false crash to zero in years with no deal yet, so the dashed projection carries the forecast instead.
- **The projection is anchored to the last observed point**, not to the fitted intercept. Because the total jumps as deals start and end, a raw fitted line floats away from where the data actually ends; anchoring keeps the two lines joined.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency. Saves `charts/tv_rights.png`.

## Where the data comes from

Real deal terms compiled from [Sports Media Watch's Sports Media Rights Index](https://www.sportsmediawatch.com/sports-media-rights-deals-index/) and league announcements. Each row's `source` column names the reporting. Everything is in **billions**.

## File format

`data/tv_deals.csv`:

```
league,start_year,end_year,total_value_billions,source
```

## Files

```
Sports-tv-rights-trends/
├── README.md
├── main.py
├── charts/
│   └── tv_rights.png
└── data/
    └── tv_deals.csv
```
