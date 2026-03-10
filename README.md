# World Health Stats Analyzer

A simple Python project to explore and analyze public health data across countries — BMI, obesity rates, diabetes, life expectancy, and healthcare spending.

Built this to practice working with real-world data using just core Python (no pandas or anything, just csv, json, statistics, collections).

---

## Dataset

`data/world_health_stats.csv` — contains health indicators for 45+ countries across 6 regions:
- Obesity Rate (%)
- Average BMI
- Diabetes Rate (%)
- Hypertension Rate (%)
- Life Expectancy (years)
- Health Expenditure (% of GDP)
- Population (millions)

Data is modeled after WHO / Global Health Observatory public datasets.

---

## What it does

- Loads and parses the CSV manually using the `csv` module
- Computes basic summary stats (min, max, mean) using `statistics`
- Groups obesity rates by world region
- Ranks top/bottom countries for obesity and life expectancy
- Compares diabetes rates between high-obesity and low-obesity countries
- Checks if higher healthcare spending links to longer life expectancy
- Saves a JSON summary report to `outputs/health_summary.json`

---

## How to run

```bash
python analyze.py
```

No installations needed — only standard library modules used.

---

## Project structure

```
health-data-analysis/
├── data/
│   └── world_health_stats.csv
├── outputs/
│   └── health_summary.json   # generated after running
├── analyze.py
└── README.md
```

---

## Modules used

| Module | Purpose |
|---|---|
| `csv` | Reading the dataset |
| `json` | Saving the output summary |
| `statistics` | Mean, median calculations |
| `collections` | Grouping data by region |
| `os` | File path handling |

---

## Sample output

```
========================================
  WORLD HEALTH STATS - BASIC SUMMARY
========================================
  Total countries loaded : 45
  Regions covered        : 6
  Obesity Rate  -> min: 2.1%  max: 36.2%  avg: 18.4%
  Avg BMI       -> min: 20.7  max: 28.8   avg: 25.5
  Life Expectancy -> min: 54.3  max: 84.3  avg: 76.1
```
