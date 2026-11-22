import pandas as pd
import matplotlib.pyplot as plt
# LOAD THE SLEEP CSV FILE
data = pd.read_csv("sleep.csv")

# SHOW FIRST 10 ROWS
print("\nFIRST 10 ROWS:")
print(data.head(10))

# SHOW COLUMN NAMES
print("\nCOLUMN NAMES:")
print(data.columns.tolist())

# SHOW DATASET SIZE
print("\nDATASET SIZE:")
print(data.shape)

# SHOW DATA TYPES
print("\nDATA TYPES:")
print(data.dtypes)

# CHECK FOR MISSING VALUES
print("\nMISSING VALUES:")
print(data.isnull().sum())

# CHECK FOR DUPLICATE ROWS
print("\nDUPLICATE ROWS:")
print(data.duplicated().sum())

# SHOW DATA SOURCES
print("\nDATA SOURCES:")
print(data["source"].value_counts())

#########################################
#NORMALISE SOURCE NAMES AND ONLY KEEP APPLE DATA
data["source"] = (data["source"].str.replace("\u00a0", " ", regex=False).str.strip())
# KEEP ONLY APPLE WATCH SLEEP DATA
apple_watch_sleep = data[data["source"] == "Bernard’s Apple Watch"].copy()

# SHOW APPLE WATCH SLEEP DATASET SIZE
print("\nAPPLE WATCH SLEEP DATASET SIZE:")
print(apple_watch_sleep.shape)

# SHOW ALL SLEEP CATEGORIES
print("\nAPPLE WATCH SLEEP CATEGORIES:")
print(apple_watch_sleep["value"].value_counts())

########################################################
#DATE RANGE
# CONVERT SLEEP DATES INTO DATETIME FORMAT
apple_watch_sleep["start_date"] = pd.to_datetime(apple_watch_sleep["start_date"],utc=True)
apple_watch_sleep["end_date"] = pd.to_datetime(apple_watch_sleep["end_date"],utc=True)
# SHOW FIRST AND LAST SLEEP RECORD
print("\nAPPLE WATCH SLEEP DATE RANGE:")
print("First reading:", apple_watch_sleep["start_date"].min())
print("Last reading:", apple_watch_sleep["start_date"].max())

##########################################################
# CALCULATE THE DURATION OF EACH SLEEP RECORD IN MINUTES
apple_watch_sleep["duration_minutes"] = (apple_watch_sleep["end_date"] -apple_watch_sleep["start_date"]).dt.total_seconds() / 60

# SHOW FIRST 10 SLEEP RECORDS WITH THEIR DURATION
print("\nSLEEP RECORD DURATIONS:")
print(apple_watch_sleep[["value", "start_date", "end_date", "duration_minutes"]].head(10))
# SHOW DURATION STATISTICS
print("\nSLEEP SEGMENT DURATION STATISTICS:")
print(apple_watch_sleep["duration_minutes"].describe())

############################################################
#TIME SPENT IN EACH SLEEP STAGES
# CALCULATE TOTAL TIME FOR EACH SLEEP STAGE
sleep_stage_summary = apple_watch_sleep.groupby("value")["duration_minutes"].agg(total_minutes="sum",average_segment="mean",number_of_segments="count").reset_index()
# CONVERT TOTA MINUTES INTO HOURS
sleep_stage_summary["total_hours"] = (sleep_stage_summary["total_minutes"] / 60)

print("\nSLEEP STAGE SUMMARY:")
print(sleep_stage_summary)

##################################################################
#CALCULATE THE SLEEP GOT PER NIGHT
# CREATE A SLEEP DATE USING THE DATE THE SLEEP RECORD ENDS
apple_watch_sleep["sleep_date"] = apple_watch_sleep["end_date"].dt.date

# CREATE SHORTER NAMES FOR THE SLEEP STAGES
sleep_stage_map = {
    "HKCategoryValueSleepAnalysisAsleepCore": "core",
    "HKCategoryValueSleepAnalysisAsleepDeep": "deep",
    "HKCategoryValueSleepAnalysisAsleepREM": "rem",
    "HKCategoryValueSleepAnalysisAwake": "awake",
    "HKCategoryValueSleepAnalysisAsleepUnspecified": "unspecified"
}

apple_watch_sleep["sleep_stage"] = apple_watch_sleep["value"].map(sleep_stage_map)
# CALCULATE TOTAL MINUTES FOR EACH SLEEP STAGE PER NIGHT
nightly_sleep = apple_watch_sleep.groupby(["sleep_date", "sleep_stage"])["duration_minutes"].sum().unstack(fill_value=0).reset_index()
# CALCULATE TOTAL ACTUAL SLEEP TIME
nightly_sleep["total_sleep_minutes"] = (nightly_sleep.get("core", 0)+ nightly_sleep.get("deep", 0)+ nightly_sleep.get("rem", 0)+ nightly_sleep.get("unspecified", 0))
# CONVERT TOTAL SLEEP INTO HOURS
nightly_sleep["total_sleep_hours"] = (nightly_sleep["total_sleep_minutes"] / 60)
# SHOW FIRST 10 NIGHTS
print("\nNIGHTLY SLEEP DATA:")
print(nightly_sleep.head(10))
# SHOW TOTAL SLEEP STATISTICS
print("\nTOTAL SLEEP HOURS STATISTICS:")
print(nightly_sleep["total_sleep_hours"].describe())

##################################################
#Incomlpete nights
# Check fio less then 3 hours of sleep
print("\nNIGHTS WITH LESS THAN 3 HOURS OF SLEEP:")
print(nightly_sleep[nightly_sleep["total_sleep_hours"] < 3][["sleep_date", "total_sleep_hours"]])

print("\nNUMBER OF NIGHTS WITH LESS THAN 3 HOURS:")
print((nightly_sleep["total_sleep_hours"] < 3).sum())

#######################################################
#MISSING DATA
# CONVERT SLEEP DATE TO DATETIME
nightly_sleep["sleep_date"] = pd.to_datetime(nightly_sleep["sleep_date"])
# CREATE ALL EXPECTED SLEEP DATES
all_sleep_dates = pd.date_range(start=nightly_sleep["sleep_date"].min(),end=nightly_sleep["sleep_date"].max(),freq="D")

# FIND MISSING SLEEP DATES
missing_sleep_dates = all_sleep_dates.difference(nightly_sleep["sleep_date"])

print("\nEXPECTED NUMBER OF SLEEP DAYS:")
print(len(all_sleep_dates))
print("\nACTUAL NUMBER OF SLEEP DAYS:")
print(len(nightly_sleep))
print("\nNUMBER OF MISSING SLEEP DAYS:")
print(len(missing_sleep_dates))


plt.figure(figsize=(12, 6))
plt.plot(nightly_sleep["sleep_date"],nightly_sleep["total_sleep_hours"])
plt.title("Nightly Sleep Duration Over Time")
plt.xlabel("Date")
plt.ylabel("Sleep Hours")
plt.tight_layout()
plt.show()