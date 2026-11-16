import pandas as pd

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
apple_watch_sleep = data[data["source"] == "Cian’s Apple Watch"].copy()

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