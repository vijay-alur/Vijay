# pandas_example.py
import pandas as pd

# 1) Create a sample DataFrame and save to CSV
df = pd.DataFrame({
    "date": [
        "2025-01-01", "2025-01-02", "2025-01-03", "2025-01-04", "2025-01-05",
        "2025-01-06", "2025-01-07", None,           "2025-01-09", "2025-01-10",
        "2025-01-11", "2025-01-12"
    ],
    "category": [
        "A", "B", "A", "B", "C",
        "A", "C", "B", "C", "A",
        "B", "C"
    ],
    "value": [
        10, 20, None, 40, 25,
        15, 30, None, 50, 45,
        35, None
    ]
})
df.to_json("sample.json", orient="records", date_format="iso")

# 2) Read JSON into DataFrame
df = pd.read_json("sample.json", orient="records")

# 3) Basic inspection
print("Head:\n", df.head(), "\n")
print("Dtypes:\n", df.dtypes, "\n")
print("Summary:\n", df.describe(include='all'), "\n")

# 4) Cleaning: parse dates, drop rows with missing value in 'value'
df["date"] = pd.to_datetime(df["date"], errors="coerce")
df_clean = df.dropna(subset=["value"]).copy()
df_clean["value"] = df_clean["value"].astype(float)

# 5) Feature: add rolling mean (example) and a flag
df_clean["value_rolling_mean"] = df_clean["value"].rolling(2, min_periods=1).mean()
df_clean["is_high"] = df_clean["value"] > df_clean["value"].mean()

# 6) Aggregation: group by category
agg = df_clean.groupby("category").agg(
    count=("value", "count"),
    mean_value=("value", "mean"),
    max_value=("value", "max")
).reset_index()

print("Cleaned Data:\n", df_clean, "\n")
print("Aggregated:\n", agg, "\n")

# 7) Save results as JSON
df_clean.to_json("sample_clean.json", orient="records", date_format="iso")
agg.to_json("sample_agg.json", orient="records", date_format="iso")

# plotting: time series and aggregation bar chart
import matplotlib.pyplot as plt

# ensure dates sorted for the time series
df_ts = df_clean.sort_values("date")

fig, axes = plt.subplots(2, 1, figsize=(8, 8), constrained_layout=True)

# Time series plot
axes[0].plot(df_ts["date"], df_ts["value"], marker="o", linestyle="-")
axes[0].set_title("Value over Time")
axes[0].set_xlabel("date")
axes[0].set_ylabel("value")

# Aggregation bar chart
axes[1].bar(agg["category"], agg["max_value"])
axes[1].set_title("Max Value by Category")
axes[1].set_xlabel("category")
axes[1].set_ylabel("mean_value")

plt.savefig("plots.png")
plt.show()