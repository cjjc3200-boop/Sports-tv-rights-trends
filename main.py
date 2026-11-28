#!/usr/bin/env python3
"""Chart sports-league TV deal values by year and project the total to 2040.

Each deal's total value is spread evenly across the years it covers to get
an annual value; annual values are summed per year across leagues; a linear
trend is fitted to the yearly totals and extended to 2040.

Usage:
    pip install matplotlib
    python main.py

Reads: data/tv_deals.csv
Columns: league, start_year, end_year, total_value_billions, source

Headline deal totals differ from annual values -- this script converts
everything to an annual figure so leagues are comparable.
"""

import csv
import os
import sys

DATA_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "data", "tv_deals.csv"
)
CHART_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), "charts", "tv_rights.png"
)
PROJECT_TO = 2040


def load_deals(path):
    """Return a list of deal dicts. Empty on failure."""
    if not os.path.exists(path):
        print("Data file not found: %s" % path)
        print("Add deal rows and run again. See README.md for the format.")
        return []
    deals = []
    with open(path, newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        for row in reader:
            try:
                start = int(row["start_year"])
                end = int(row["end_year"])
                total = float(row["total_value_billions"])
            except (KeyError, TypeError, ValueError):
                continue
            if end < start:
                continue
            deals.append(
                {
                    "league": (row.get("league") or "?").strip(),
                    "start": start,
                    "end": end,
                    "total": total,
                }
            )
    return deals


def annual_by_league(deals):
    """Return {league: {year: annual_billions}} and the set of years."""
    per_league = {}
    years = set()
    for deal in deals:
        span = deal["end"] - deal["start"] + 1
        if span <= 0:
            continue
        per_year = deal["total"] / span
        series = per_league.setdefault(deal["league"], {})
        for year in range(deal["start"], deal["end"] + 1):
            series[year] = series.get(year, 0.0) + per_year
            years.add(year)
    return per_league, years


def least_squares(points):
    """Return (slope, intercept) for points as (year, value), or None."""
    n = len(points)
    if n < 2:
        return None
    sum_x = sum(p[0] for p in points)
    sum_y = sum(p[1] for p in points)
    sum_xy = sum(p[0] * p[1] for p in points)
    sum_xx = sum(p[0] * p[0] for p in points)
    denom = n * sum_xx - sum_x * sum_x
    if denom == 0:
        return None
    slope = (n * sum_xy - sum_x * sum_y) / denom
    intercept = (sum_y - slope * sum_x) / n
    return slope, intercept


def main():
    deals = load_deals(DATA_FILE)
    if not deals:
        print("No deals to chart. The data file is empty or unreadable.")
        return 0

    per_league, years = annual_by_league(deals)
    if not years:
        print("No usable deals found.")
        return 0

    first_year = min(years)
    last_year = max(years)
    all_years = list(range(first_year, PROJECT_TO + 1))

    total_series = []
    for year in all_years:
        total = sum(series.get(year, 0.0) for series in per_league.values())
        total_series.append((year, total))

    # Only years with at least one active deal count as observed. Years inside
    # the overall range but with no deal running would otherwise contribute a
    # false 0.0 and drag the fitted trend down.
    observed = [(y, v) for y, v in total_series if v > 0 and y <= last_year]
    fit = least_squares(observed)

    print("Sports TV Rights Trends")
    print("-" * 46)
    print("Deals loaded: %d across %d league(s)" % (len(deals), len(per_league)))
    print("Observed years: %d-%d" % (first_year, last_year))
    if fit:
        slope, intercept = fit
        print("Observed trend: %+.3f billion per year" % slope)
    print("\nAnnual total at the last observed year (%d): %.2fB" % (last_year, observed[-1][1]))

    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
        from matplotlib.ticker import MaxNLocator
    except ImportError:
        print("\nmatplotlib not installed -- skipping chart.")
        print("Install it with: pip install matplotlib")
        return 0

    plt.figure(figsize=(11, 6.5))
    for league, series in sorted(per_league.items()):
        xs = sorted(series)
        ys = [series[x] for x in xs]
        plt.plot(xs, ys, marker="o", markersize=3, label=league)

    # Plot the total only where deals exist. Drawing it past the last deal end
    # would show a false crash to zero in years with no deals on the books yet.
    observations = [(y, v) for y, v in observed]
    plt.plot([p[0] for p in observations], [p[1] for p in observations],
             color="#14110f", linewidth=2.2, label="Total (all leagues, observed)")

    # Extend the observed trend from the LAST observed point, not from the
    # fitted intercept. The yearly total jumps as deals start and end, so a
    # raw fitted line can float far from where the data actually ends and the
    # projection would look detached. Anchoring keeps the two lines joined.
    if fit:
        slope = fit[0]
        anchor_year, anchor_value = observations[-1]
        proj_years = list(range(last_year + 1, PROJECT_TO + 1))
        proj_values = [anchor_value + slope * (y - anchor_year) for y in proj_years]
        plt.plot([anchor_year] + proj_years, [anchor_value] + proj_values, "--",
                 color="#c1440e", linewidth=2,
                 label="Projected total trend")

    plt.axvline(last_year, color="#999", linestyle=":", linewidth=1)
    plt.title("Sports TV Rights -- Annual Value by League, Projected to %d" % PROJECT_TO)
    plt.xlabel("Year")
    plt.ylabel("Annual value (billions USD)")
    plt.xlim(first_year - 1, PROJECT_TO + 1)
    plt.gca().xaxis.set_major_locator(MaxNLocator(integer=True))
    plt.legend(fontsize=8)
    plt.grid(alpha=0.3)
    plt.tight_layout()
    os.makedirs(os.path.dirname(CHART_FILE), exist_ok=True)
    plt.savefig(CHART_FILE, dpi=150)
    print("Chart saved to %s" % CHART_FILE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
