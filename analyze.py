import csv
import json
import statistics
import os
from collections import defaultdict

# ─────────────────────────────────────────────
#  just a simple script i wrote to explore the
#  WHO-style health dataset i found online
#  -- Harshit
# ─────────────────────────────────────────────

DATA_FILE = "data/world_health_stats.csv"
OUTPUT_DIR = "outputs"


def load_data(filepath):
    data = []
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # convert numeric columns to float
            for col in ["Obesity_Rate", "Avg_BMI", "Diabetes_Rate",
                        "Hypertension_Rate", "Life_Expectancy",
                        "Health_Expenditure_GDP", "Population_Millions"]:
                try:
                    row[col] = float(row[col])
                except ValueError:
                    row[col] = None
            data.append(row)
    return data


def basic_summary(data):
    print("\n========================================")
    print("  WORLD HEALTH STATS - BASIC SUMMARY")
    print("========================================")
    print(f"  Total countries loaded : {len(data)}")

    regions = set(row["Region"] for row in data)
    print(f"  Regions covered        : {len(regions)}")
    print(f"  Regions                : {', '.join(sorted(regions))}")

    obesity_vals = [r["Obesity_Rate"] for r in data if r["Obesity_Rate"] is not None]
    bmi_vals     = [r["Avg_BMI"] for r in data if r["Avg_BMI"] is not None]
    life_vals    = [r["Life_Expectancy"] for r in data if r["Life_Expectancy"] is not None]

    print(f"\n  Obesity Rate  -> min: {min(obesity_vals):.1f}%  max: {max(obesity_vals):.1f}%  avg: {statistics.mean(obesity_vals):.1f}%")
    print(f"  Avg BMI       -> min: {min(bmi_vals):.1f}      max: {max(bmi_vals):.1f}      avg: {statistics.mean(bmi_vals):.1f}")
    print(f"  Life Expectancy -> min: {min(life_vals):.1f}   max: {max(life_vals):.1f}   avg: {statistics.mean(life_vals):.1f}")


def obesity_by_region(data):
    print("\n========================================")
    print("  OBESITY RATE BY REGION (avg %)")
    print("========================================")

    region_data = defaultdict(list)
    for row in data:
        if row["Obesity_Rate"] is not None:
            region_data[row["Region"]].append(row["Obesity_Rate"])

    region_avgs = {}
    for region, vals in region_data.items():
        region_avgs[region] = round(statistics.mean(vals), 2)

    # sort highest to lowest
    sorted_regions = sorted(region_avgs.items(), key=lambda x: x[1], reverse=True)

    for region, avg in sorted_regions:
        bar = "█" * int(avg / 2)  # simple ascii bar
        print(f"  {region:<15} {avg:>5}%  {bar}")

    return region_avgs


def top_bottom_countries(data, metric, label, n=5):
    print(f"\n========================================")
    print(f"  TOP & BOTTOM {n} COUNTRIES — {label}")
    print(f"========================================")

    filtered = [r for r in data if r[metric] is not None]
    sorted_data = sorted(filtered, key=lambda x: x[metric], reverse=True)

    print(f"\n  Highest {label}:")
    for i, row in enumerate(sorted_data[:n], 1):
        print(f"    {i}. {row['Country']:<20} {row[metric]}")

    print(f"\n  Lowest {label}:")
    for i, row in enumerate(sorted_data[-n:], 1):
        print(f"    {i}. {row['Country']:<20} {row[metric]}")


def diabetes_vs_obesity(data):
    """
    trying to see if countries with high obesity
    also tend to have higher diabetes rates
    """
    print("\n========================================")
    print("  DIABETES vs OBESITY (rough check)")
    print("========================================")

    high_obesity   = [r for r in data if r["Obesity_Rate"] and r["Obesity_Rate"] >= 25]
    low_obesity    = [r for r in data if r["Obesity_Rate"] and r["Obesity_Rate"] < 15]

    avg_diabetes_high = statistics.mean([r["Diabetes_Rate"] for r in high_obesity if r["Diabetes_Rate"]])
    avg_diabetes_low  = statistics.mean([r["Diabetes_Rate"] for r in low_obesity  if r["Diabetes_Rate"]])

    print(f"\n  Countries with obesity >= 25% -> avg diabetes rate: {avg_diabetes_high:.2f}%")
    print(f"  Countries with obesity <  15% -> avg diabetes rate: {avg_diabetes_low:.2f}%")
    print(f"\n  Difference: {avg_diabetes_high - avg_diabetes_low:.2f}%")
    print("  (higher obesity group does seem to have more diabetes — not surprising)")


def life_expectancy_vs_spending(data):
    """
    does spending more on healthcare = longer life?
    let's see roughly
    """
    print("\n========================================")
    print("  LIFE EXPECTANCY vs HEALTH SPENDING")
    print("========================================")

    high_spend = [r for r in data if r["Health_Expenditure_GDP"] and r["Health_Expenditure_GDP"] >= 9]
    low_spend  = [r for r in data if r["Health_Expenditure_GDP"] and r["Health_Expenditure_GDP"] < 5]

    avg_life_high = statistics.mean([r["Life_Expectancy"] for r in high_spend if r["Life_Expectancy"]])
    avg_life_low  = statistics.mean([r["Life_Expectancy"] for r in low_spend  if r["Life_Expectancy"]])

    print(f"\n  Countries spending >= 9% GDP on health -> avg life expectancy: {avg_life_high:.1f} yrs")
    print(f"  Countries spending <  5% GDP on health -> avg life expectancy: {avg_life_low:.1f} yrs")
    print(f"\n  Gap: {avg_life_high - avg_life_low:.1f} years")


def save_summary_json(data, region_avgs):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    obesity_vals = [r["Obesity_Rate"] for r in data if r["Obesity_Rate"]]
    life_vals    = [r["Life_Expectancy"] for r in data if r["Life_Expectancy"]]
    diabetes_vals = [r["Diabetes_Rate"] for r in data if r["Diabetes_Rate"]]

    summary = {
        "total_countries": len(data),
        "global_averages": {
            "obesity_rate_pct"       : round(statistics.mean(obesity_vals), 2),
            "life_expectancy_years"  : round(statistics.mean(life_vals), 2),
            "diabetes_rate_pct"      : round(statistics.mean(diabetes_vals), 2),
        },
        "obesity_by_region": region_avgs,
        "most_obese_country"  : max(data, key=lambda x: x["Obesity_Rate"] or 0)["Country"],
        "least_obese_country" : min(data, key=lambda x: x["Obesity_Rate"] or 99)["Country"],
        "highest_life_expectancy" : max(data, key=lambda x: x["Life_Expectancy"] or 0)["Country"],
        "lowest_life_expectancy"  : min(data, key=lambda x: x["Life_Expectancy"] or 99)["Country"],
    }

    out_path = os.path.join(OUTPUT_DIR, "health_summary.json")
    with open(out_path, "w") as f:
        json.dump(summary, f, indent=4)

    print(f"\n  Summary saved to -> {out_path}")


def main():
    print("\nLoading data...")
    data = load_data(DATA_FILE)

    basic_summary(data)
    region_avgs = obesity_by_region(data)
    top_bottom_countries(data, "Obesity_Rate", "OBESITY RATE (%)")
    top_bottom_countries(data, "Life_Expectancy", "LIFE EXPECTANCY (yrs)")
    diabetes_vs_obesity(data)
    life_expectancy_vs_spending(data)
    save_summary_json(data, region_avgs)

    print("\n========================================")
    print("  Done! Check outputs/health_summary.json")
    print("========================================\n")


if __name__ == "__main__":
    main()
