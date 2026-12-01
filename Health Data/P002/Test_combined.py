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