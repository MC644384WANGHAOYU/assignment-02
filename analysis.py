from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter
import pandas as pd
from statsmodels.tsa.seasonal import seasonal_decompose

ROOT = Path(__file__).resolve().parent
SOURCE = "Data: Statistics and Census Service (DSEC), Macao SAR"
BLUE = "#176664"
ORANGE = "#a34b20"


def save_chart(figure, filename):
    figure.text(0.02, 0.015, SOURCE, fontsize=9, color="#42555b")
    figure.tight_layout(rect=(0, 0.045, 1, 1))
    figure.savefig(ROOT / "figures" / filename, dpi=160, facecolor="white")
    plt.close(figure)


def calendar_seasonality(arrivals):
    component = seasonal_decompose(arrivals, model="additive", period=12).seasonal
    return component.groupby(component.index.month).mean()


def main():
    monthly = pd.read_csv(ROOT / "data" / "monthly_arrivals.csv", parse_dates=["month"])
    arrivals = monthly.set_index("month")["arrivals"]
    expected = pd.date_range("2008-01-01", "2026-07-01", freq="MS")
    if list(arrivals.index) != list(expected) or arrivals.isna().any() or (arrivals <= 0).any():
        raise ValueError("Expected one positive arrival count per month from January 2008 through July 2026")
    year_2019 = arrivals.loc["2019"]
    baseline = year_2019.groupby(year_2019.index.month).first()
    recovery = 100 * arrivals / arrivals.index.month.map(baseline)
    yoy = arrivals.pct_change(12) * 100
    (ROOT / "figures").mkdir(exist_ok=True)

    fig, axis = plt.subplots(figsize=(10, 4.5))
    observed = recovery.loc["2019":]
    axis.plot(observed.index, observed, color=BLUE, linewidth=2)
    axis.axhline(100, color="#616e73", linestyle="--", label="Same month in 2019")
    axis.set(title="Monthly visitor recovery relative to 2019", ylabel="Share of 2019 same-month volume", ylim=(0, None))
    axis.yaxis.set_major_formatter(PercentFormatter())
    axis.grid(axis="y", alpha=0.25)
    axis.legend(loc="lower right", frameon=False)
    save_chart(fig, "recovery-index.png")

    fig, axis = plt.subplots(figsize=(10, 4.5))
    months = pd.date_range("2025-01-01", periods=12, freq="MS").strftime("%b")
    axis.plot(months, calendar_seasonality(arrivals) / 1000, color=BLUE, marker="o", label="2008–July 2026")
    axis.plot(months, calendar_seasonality(arrivals.loc[:"2019"]) / 1000, color=ORANGE, marker="s", label="2008–2019")
    axis.axhline(0, color="#616e73", linewidth=1)
    axis.set(title="Seasonal signal depends on the analysis window", ylabel="Seasonal component (thousand arrivals)")
    axis.grid(axis="y", alpha=0.25)
    axis.legend(loc="upper left", frameon=False)
    save_chart(fig, "seasonal-sensitivity.png")

    recent, reference = arrivals.loc["2026-01":"2026-07"], arrivals.loc["2019-01":"2019-07"]
    print(f"July 2026: {recent.iloc[-1]:,} arrivals, {recovery.iloc[-1]:.2f}% of July 2019, {yoy.iloc[-1]:.2f}% YoY")
    print(f"January–July 2026: {recent.sum():,} arrivals, {100 * recent.sum() / reference.sum():.2f}% of matched 2019 period")


if __name__ == "__main__":
    main()
