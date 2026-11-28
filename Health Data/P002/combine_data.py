import pandas as pd

rhr = pd.read_csv("resting_heart_rate.csv")
hrv = pd.read_csv("hrv.csv")
rr = pd.read_csv("respiratory_rate.csv")
sleep = pd.read_csv("sleep.csv")
steps = pd.read_csv("steps.csv")
temp = pd.read_csv("wrist_temperature.csv")

for df in [rhr, hrv, rr, sleep, steps, temp]:
    df["source"] = (df["source"].str.replace("\u00a0", " ", regex=False).str.strip())

#date to datetime format
rhr["start_date"] = pd.to_datetime(rhr["start_date"], utc=True)
hrv["start_date"] = pd.to_datetime(hrv["start_date"], utc=True)
rr["start_date"] = pd.to_datetime(rr["start_date"], utc=True)
sleep["start_date"] = pd.to_datetime(sleep["start_date"], utc=True)
sleep["end_date"] = pd.to_datetime(sleep["end_date"], utc=True)
steps["start_date"] = pd.to_datetime(steps["start_date"], utc=True)
temp["start_date"] = pd.to_datetime(temp["start_date"], utc=True)

#ONLY APPLE WATCH RESTING HEART RATE DATA
rhr = rhr[rhr["source"] == "Bernard’s Apple Watch"].copy()
#CREATE DATE COLUMN
rhr["date"] = rhr["start_date"].dt.date
#REATE ONE RESTING HEART RATE VALUE PER DAY
daily_rhr = rhr.groupby("date")["value"].mean().reset_index()
# RENAME VALUE COLUMN
daily_rhr = daily_rhr.rename(columns={"value": "resting_hr"})

# KEEP ONLY APPLE WATCH HRV DATA
hrv = hrv[hrv["source"] == "Bernard’s Apple Watch"].copy()
# CREATE DATE COLUMN
hrv["date"] = hrv["start_date"].dt.date

# CREATE ONE HRV VALUE PER DAY
daily_hrv = hrv.groupby("date")["value"].mean().reset_index()
# RENAME VALUE COLUMN
daily_hrv = daily_hrv.rename(columns={"value": "hrv"})
# KEEP ONLY APPLE WATCH RESPIRATORY RATE DATA
rr = rr[rr["source"] == "Bernard’s Apple Watch"].copy()
# CREATE DATE COLUMN
rr["date"] = rr["start_date"].dt.date
# CREATE ONE RESPIRATORY RATE VALUE PER DAY
daily_rr = rr.groupby("date")["value"].mean().reset_index()
# RENAME VALUE COLUMN
daily_rr = daily_rr.rename(columns={"value": "respiratory_rate"})

# SHOW THE FIRST FEW ROWS OF EACH DAILY DATASET
print("\nDAILY RESTING HEART RATE:")
print(daily_rhr.head())
print("\nDAILY HRV:")
print(daily_hrv.head())
print("\nDAILY RESPIRATORY RATE:")
print(daily_rr.head())

# KEEP ONLY APPLE WATCH SLEEP DATA
sleep = sleep[sleep["source"] == "Bernard’s Apple Watch"].copy()

# CALCULATE DURATION OF EACH SLEEP STAGE IN MINUTES
sleep["duration_minutes"] = (sleep["end_date"] - sleep["start_date"]).dt.total_seconds() / 60

# USE THE DATE THE SLEEP PERIOD ENDS AS THE SLEEP DATE
sleep["date"] = sleep["end_date"].dt.date

# KEEP ONLY ACTUAL SLEEP STAGES
sleep_stages = [
    "HKCategoryValueSleepAnalysisAsleepCore",
    "HKCategoryValueSleepAnalysisAsleepDeep",
    "HKCategoryValueSleepAnalysisAsleepREM",
    "HKCategoryValueSleepAnalysisAsleepUnspecified"
]

sleep_actual = sleep[sleep["value"].isin(sleep_stages)].copy()

# CREATE TOTAL SLEEP TIME PER NIGHT
daily_sleep = sleep_actual.groupby("date")["duration_minutes"].sum().reset_index()

# CONVERT SLEEP MINUTES INTO HOURS
daily_sleep["sleep_hours"] = (daily_sleep["duration_minutes"] / 60)

# REMOVE THE MINUTES COLUMN
daily_sleep = daily_sleep[["date", "sleep_hours"]]

# KEEP APPLE WATCH AND IPHONE STEP DATA
steps = steps[steps["source"].isin(["Bernard’s Apple Watch","Bernard’s phone"])].copy()
# CREATE DATE COLUMN
steps["date"] = steps["start_date"].dt.date
# SUM STEPS BY DATE AND SOURCE
daily_steps = (steps.groupby(["date", "source"])["value"].sum().unstack())

# RENAME BOTH DEVICE COLUMNS
daily_steps = daily_steps.rename(columns={"Bernard’s Apple Watch": "apple_watch_steps","Bernard’s phone": "iphone_steps"}).reset_index()

# KEEP ONLY APPLE WATCH WRIST TEMPERATURE
temp = temp[temp["source"] == "Bernard’s Apple Watch"].copy()
# CREATE DATE COLUMN
temp["date"] = temp["start_date"].dt.date
# CREATE ONE WRIST TEMPERATURE VALUE PER DAY
daily_temp = temp.groupby("date")["value"].mean().reset_index()
# RENAME VALUE COLUMN
daily_temp = daily_temp.rename(columns={"value": "wrist_temperature"})

# SHOW THE NEW DAILY TABLES
print("\nDAILY SLEEP:")
print(daily_sleep.head())

print("\nDAILY STEPS:")
print(daily_steps.head())

print("\nDAILY WRIST TEMPERATURE:")
print(daily_temp.head())

##############
#Merge all health together
# MERGE ALL DAILY HEALTH DATASETS TOGETHER
combined_data = daily_rhr.merge(daily_hrv,on="date",how="outer")
combined_data = combined_data.merge(daily_rr,on="date",how="outer")
combined_data = combined_data.merge(daily_sleep,on="date",how="outer")
combined_data = combined_data.merge(daily_steps,on="date",how="outer")
combined_data = combined_data.merge(daily_temp,on="date",how="outer")

combined_data = combined_data.sort_values("date").reset_index(drop=True)

print("\nCOMBINED DAILY DATA:")
print(combined_data.head(10))
print("\nCOMBINED DATA COLUMNS:")
print(combined_data.columns.tolist())
print("\nCOMBINED DATASET SIZE:")
print(combined_data.shape)
print("\nMISSING VALUES:")
print(combined_data.isnull().sum())

################################
"""
Apple phone steps data overlaping the apple watch health steps data
"""
# CONVERT DATE COLUMN INTO DATETIME FORMAT
combined_data["date"] = pd.to_datetime(combined_data["date"])

# KEEP THE PERIOD WHERE APPLE WATCH HEALTH DATA EXISTS
combined_overlap = combined_data[combined_data["date"] >= "2026-02-07"].copy()
# SORT BY DATE
combined_overlap = combined_overlap.sort_values("date").reset_index(drop=True)

print("\nCOMBINED OVERLAPPING HEALTH DATA:")
print(combined_overlap.head(10))
print("\nOVERLAPPING DATASET SIZE:")
print(combined_overlap.shape)
print("\nMISSING VALUES IN OVERLAPPING DATA:")
print(combined_overlap.isnull().sum())

################################
# LIST THE HEALTH MEASUREMENTS TO CHECK
health_columns = [
    "resting_hr",
    "hrv",
    "respiratory_rate",
    "sleep_hours",
    "apple_watch_steps",
    "iphone_steps",
    "wrist_temperature"
]

# COUNT HOW MANY MEASUREMENTS ARE AVAILABLE EACH DAY
combined_overlap["available_measurements"] = (combined_overlap[health_columns].notna().sum(axis=1))

# SHOW HOW MANY DAYS HAVE EACH NUMBER OF AVAILABLE MEASUREMENTS
print("\nAVAILABLE MEASUREMENTS PER DAY:")
print(combined_overlap["available_measurements"].value_counts().sort_index())

# FIND DAYS WHERE ALL 7 MEASUREMENTS ARE AVAILABLE
complete_days = combined_overlap[combined_overlap[health_columns].notna().all(axis=1)]
print("\nNUMBER OF DAYS WITH ALL 7 MEASUREMENTS:")
print(len(complete_days))

# FIND DAYS WITH AT LEAST 5 MEASUREMENTS AVAILABLE
at_least_five = combined_overlap[combined_overlap["available_measurements"] >= 5]
print("\nNUMBER OF DAYS WITH AT LEAST 5 MEASUREMENTS:")
print(len(at_least_five))

# CALCULATE DATA COVERAGE PERCENTAGE FOR EACH MEASUREMENT
coverage = (combined_overlap[health_columns].notna().mean()* 100)
print("\nDATA COVERAGE PERCENTAGE:")
print(coverage.round(1))

# SAVE THE OVERLAPPING HEALTH DATASET
combined_overlap.to_csv("combined_health_data_overlap.csv",index=False)