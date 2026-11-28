# Sports TV Rights Trends

A Python script that charts sports-league TV deal values by year and projects the total forward to **2040**.

## How deals are spread across their years

A TV deal is a lump sum paid over a span of years. To get an **annual value**, the script spreads the total evenly across every year the deal runs:

```
annual_value = total_value_billions / (end_year - start_year + 1)
```

A deal running 2023–2030 (8 years) worth $8B contributes **$1B per year**. Those annual values stack — if three leagues overlap in a year, that year's total is their sum. The script plots each league's annual value as a line, plus a solid line for the observed total across the years deals are actually running. It fits a straight trend through those yearly totals and draws it as a **dashed** line projected to 2040. The solid total line stops at the last year a deal is on the books, so the chart never shows a false drop to zero in years with no deal signed yet.

> **Headline totals can differ from annual values.** A "$10B deal" is usually the *whole* contract, not per year. Comparing a total to an annual figure is apples to oranges — this script always converts to annual so leagues are comparable.

## How to run it

```bash
pip install matplotlib
python main.py
```

Python 3.7+. `matplotlib` is the only dependency. Saves `tv_rights.png`.

## Where to find data

Search for current rights agreements and their reported values:

- **Sportico** and **SportBusiness** — deal-value reporting.
- **Associated Press** / **Reuters** — announcements of new agreements.
- **League press releases** (NFL, NBA, MLB, NHL, MLS, NCAA).

Record the headline number, the years it covers, and the source. Keep everything in **billions**.

## File format

`data/tv_deals.csv` — one row per deal, with this header:

```
league,start_year,end_year,total_value_billions,source
```

Example row:

```
NFL,2023,2033,110.0,Sportico
```

## Files

```
Sports-tv-rights-trends/
├── README.md
├── main.py
└── data/
    └── tv_deals.csv
```

Running the script produces `tv_rights.png` in the project folder.
