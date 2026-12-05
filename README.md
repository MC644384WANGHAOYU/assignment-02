# Macao Visitor Recovery: A Matched-Month Analysis

CISC7204 Assignment 02 · Portfolio adaptation by **WANG HAOYU** of the analysis supporting the revised Pair02 proposal. Assignment 01 describes the broad trajectory. This follow-up evaluates recovery using a fixed 2019 reference and tests how the selected time window affects the estimated seasonal pattern.

The [Assignment 02 coursework folder](https://github.com/MC644384WANGHAOYU/CISC7204-MC644384-2026GitHub/tree/main/cisc7204-Assgn02-2026-MC644384) includes work from all five Moodle modules, the Dash projects, and the Macao visitor-arrivals notebook and data submitted with the revised pair proposal.

## Research question

How closely did the most recent observations approach the corresponding months of 2019, and how much does the disruption change historical estimates of a typical calendar month?

## Results

July 2026 recorded **3,542,218 arrivals**, equivalent to **100.34%** of July 2019 and **2.42%** growth over July 2025. January–July 2026 reached **24,486,664 arrivals**, **102.82%** of the same seven months in 2019. The ratio compares the same calendar months to reduce the influence of seasonality.

![Monthly recovery against the same month in 2019](figures/recovery-index.png)

The period-12 additive decomposition gives different January seasonal estimates when it includes the 2020–2022 disruption and subsequent recovery. This sensitivity makes the time window important. Additive decomposition assumes a repeated seasonal signal within each window, and arrivals alone do not measure revenue or identify a cause of the recovery.

![Seasonal estimates for the full and pre-2020 samples](figures/seasonal-sensitivity.png)

## Data and reuse

`data/monthly_arrivals.csv` contains 223 official monthly aggregate counts from January 2008 through July 2026, frozen from the 9 November 2026 DSEC snapshot. It contains the calendar month (`YYYY-MM`) and the arrival count. DSEC permits reproduction of statistical data with source attribution. [DSEC dataset](https://data.gov.mo/Detail?id=3546225a-2a34-4645-b01e-6752aed03993) · [DSEC reproduction notice](https://www.dsec.gov.mo/File/GuideToMacaoStatisticalPublication.aspx?lang=en-US#page=1) · [DSEC July 2026 release](https://www.gcs.gov.mo/news/detail/en/N26HUSjrGp)

## Reproduce the results

Use Python 3.11 or later. Run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python analysis.py
```

The script validates the monthly series, prints the recovery figures and writes the charts to `figures/`. This public version uses an independent script and public statistics underlying the analysis that accompanied the revised proposal.
