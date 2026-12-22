# Banking Analytics Dashboard

> **Portfolio practice project · Power BI · SQL · Python · DAX**

An exploration of a sample banking dataset through data preparation, exploratory analysis and a multi-page Power BI report. The goal is to make loan exposure, deposits, account balances and customer segments easier to understand through clear visuals.

## Project at a glance

| Metric | Value |
| --- | ---: |
| Sample records | 3,000 |
| Source columns | 25 |
| Bank loans (sum) | 1.774 billion |
| Bank deposits (sum) | 2.015 billion |
| Power BI report pages reviewed | 5 |

Monetary figures use the dataset's original units. The source does not establish a currency. These are descriptive totals, not financial advice or evidence of causation.

## Dashboard walkthrough

The images below are **original, static portfolio previews** recreated from grouped source values. They represent the five pages in the local Power BI report; they are not screenshots of the interactive Power BI application.

### 01 · Home

Overall record count, loan and deposit KPIs, broad customer groups, and individual account-balance measures.

![Home dashboard preview](dashboards/01-home.svg)

### 02 · Loan analysis

Explore bank loans, business lending and credit card balances. Compare bank loan totals by nationality category and loyalty tier.

![Loan analysis dashboard preview](dashboards/02-loan-analysis.svg)

### 03 · Deposit analysis

Compare bank deposits, checking and savings balances. Grouped charts help identify which customer segments contribute to recorded deposit totals.

![Deposit analysis dashboard preview](dashboards/03-deposit-analysis.svg)

### 04 · Summary

Review the main balance measures together. The sampled bank-deposit total is approximately 240.5 million higher than the bank-loan total; different account fields are not treated as mutually exclusive categories.

![Executive summary dashboard preview](dashboards/04-summary.svg)

### 05 · Drill-through

The local report has a customer drill-through table and segment charts. This privacy-safe preview preserves the analytical purpose with an aggregated loyalty-tier table, rather than exposing individual names or balances.

![Drill-through dashboard preview](dashboards/05-drill-through.svg)

## Workflow and tools

1. **Data inspection:** review the dataset structure, numeric fields and missing values.
2. **Data preparation:** explore categorical mappings and income bands; maintain readable field names.
3. **Exploratory analysis:** inspect distribution and correlation patterns with Python, pandas, NumPy, Matplotlib and Seaborn.
4. **Business intelligence:** explore Power BI KPI cards, bar charts, treemaps, slicers, DAX measures and drill-through navigation.
5. **Portfolio presentation:** publish only grouped metrics and original previews, without any row-level details.

## Repository structure

```
Banking-Analytics-Dashboard/
├── README.md
├── dashboards/
│   ├── 01-home.svg
│   ├── 02-loan-analysis.svg
│   ├── 03-deposit-analysis.svg
│   ├── 04-summary.svg
│   └── 05-drill-through.svg
├── data/
│   └── aggregate_summary.json
├── scripts/
│   └── summarize.py
└── .gitignore
```

## Reproduce the aggregate analysis

The included Python script uses only the standard library and accepts a local copy of the banking CSV that you have permission to use:

```bash
python scripts/summarize.py /path/to/Banking.csv
```

It outputs grouped totals and suppresses groups with fewer than 10 records. No customer names, account identifiers or individual financial records are exported. The SVG previews can be viewed directly in a browser or through this README.

## Attribution and data handling

This portfolio exercise is based on the reference project [Gayatri018/Banking-Dashboard](https://github.com/Gayatri018/Banking-Dashboard), which was used for learning the workflow and exploring Power BI. Credit for the original tutorial, notebook and report design belongs to its original author. The local adapted report is titled `Banking_Dashboard_AK`.

The reference repository does not display a redistribution license, and its raw CSV and PBIX contain customer-level fields. They and the original notebook are intentionally **not** republished here. This repository contains independently written documentation, an aggregate-only summary script and newly drawn previews. The raw data stays local. The drill-through preview omits individual records.

## Author

**Arunkumar Murugan** — 2026 BCA graduate developing skills in data analytics, BI and software development.

[LinkedIn](https://www.linkedin.com/in/arunkumar-murugan-5b6173274/) · [GitHub](https://github.com/arun-sw)
