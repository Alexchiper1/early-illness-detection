import pandas as pd

df = pd.read_csv("combined_health_data_overlap.csv")
df["date"] = pd.to_datetime(df["date"])

print("Number of rows:", len(df))
print("Duplicate dates:", df["date"].duplicated().sum())
print("Dates in order:", df["date"].is_monotonic_increasing)

expected_dates = pd.date_range(df["date"].min(), df["date"].max())
missing_dates = expected_dates.difference(df["date"])

print("Missing calendar dates:", len(missing_dates))

measurements = ["resting_hr", "hrv", "respiratory_rate", "sleep_hours","apple_watch_steps", "iphone_steps", "wrist_temperature"]

summary = pd.DataFrame({
    "Available days": df[measurements].notna().sum(),
    "Missing days": df[measurements].isna().sum(),
    "Coverage (%)": df[measurements].notna().mean().mul(100).round(1)
})

print(summary)

#######################
#how often rhr, hrv and rr
baseline_features = ["resting_hr", "hrv", "respiratory_rate"]

complete = df[baseline_features].notna().all(axis=1)

print("\nDAYS WITH ALL THREE BASELINE MEASUREMENTS")
print("Complete days:", complete.sum())
print("Incomplete days:", (~complete).sum())
print("Coverage (%):", round(complete.mean() * 100, 1))

#first 28 days
start = df["date"].min()
end = start + pd.Timedelta(days=27)

baseline = df.loc[df["date"].between(start, end)]

print("\nPOSSIBLE BASELINE PERIOD")
print("Start:", start.date())
print("End:", end.date())
print("Calendar days:", len(baseline))

print("\nAvailable readings per measurement:")
print(baseline[baseline_features].count().to_string())

complete_baseline = baseline[baseline_features].notna().all(axis=1)
print("\nDays with all three measurements:", complete_baseline.sum())

# statistics for candidate reference period
baseline_stats = (baseline[baseline_features].agg(["count", "mean", "std", "median", "min", "max"]).T)

print("\nBASELINE STATISTICS")
print(baseline_stats.round(2).to_string())

# Use only dates after the reference period
later_data = df.loc[df["date"] > end].copy()

for feature in baseline_features:
    mean = baseline_stats.loc[feature, "mean"]
    std = baseline_stats.loc[feature, "std"]

    # A z-score requires a valid, non-zero standard deviation
    if pd.notna(std) and std > 0:
        later_data[f"{feature}_z"] = (later_data[feature] - mean) / std
    else:
        later_data[f"{feature}_z"] = float("nan")

z_columns = [f"{feature}_z" for feature in baseline_features]

print("\nFIRST 10 DAYS AFTER THE REFERENCE PERIOD")
preview = later_data[["date"] + z_columns].head(10).copy()
preview[z_columns] = preview[z_columns].round(2)

print(preview.to_string(index=False))

# Check which days have all three z-scores available
complete_z = later_data[z_columns].notna().all(axis=1)

print("\nDAYS AVAILABLE FOR COMBINED DEVIATION ANALYSIS")
print("Days after reference period:", len(later_data))
print("Days with all three z-scores:", complete_z.sum())
print("Days missing one or more z-scores:", (~complete_z).sum())