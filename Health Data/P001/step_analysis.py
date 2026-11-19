import pandas as pd
import matplotlib.pyplot as plt
# LOAD THE STEPS CSV FILE
data = pd.read_csv("steps.csv")

# SHOW FIRST 5 ROWS
print("\nFIRST 5 ROWS:")
print(data.head())

# SHOW COLUMN NAMES
print("\nCOLUMN NAMES:")
print(data.columns.tolist())

# SHOW DATASET SIZE
print("\nDATASET SIZE:")
print(data.shape)

# SHOW DATA TYPES
print("\nDATA TYPES:")
print(data.dtypes)

# SHOW BASIC STATISTICS
print("\nSTATISTICS:")
print(data.describe())

# CHECK FOR MISSING VALUES
print("\nMISSING VALUES:")
print(data.isnull().sum())

# CHECK FOR DUPLICATE ROWS
print("\nDUPLICATE ROWS:")
print(data.duplicated().sum())

# SHOW DATA SOURCES
print("\nDATA SOURCES:")
print(data["source"].value_counts())

#################################################
#4 sources found 
# NORMALISE SOURCE NAMES
data["source"] = (data["source"].str.replace("\u00a0", " ", regex=False).str.strip())

# REMOVE DATA BELONGING TO ANOTHER PERSON
data = data[data["source"] != "Brian’s iPhone"].copy()
# CONVERT START DATE INTO DATETIME FORMAT
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)

# CREATE A DATE-ONLY COLUMN
data["date"] = data["start_date"].dt.date

# CHECK DATE RANGE FOR EACH STEP DATA SOURCE
source_dates = data.groupby("source")["start_date"].agg(first_reading="min",last_reading="max").reset_index()
print("\nSTEP DATE RANGE BY SOURCE:")
print(source_dates)
# CHECK NUMBER OF DAYS FOR EACH SOURCE
source_days = data.groupby("source")["date"].nunique()
print("\nNUMBER OF STEP DAYS BY SOURCE:")
print(source_days)

##########################################
#APPLE WATCH AND IPHONE STEP DATA
# KEEP ONLY APPLE WATCH AND IPHONE STEP DATA
step_data = data[data["source"].isin(["Cian’s Apple Watch", "Cian’s iPhone"])].copy()
# CREATE DAILY STEP TOTALS FOR EACH SOURCE
daily_steps_by_source = step_data.groupby(["date", "source"])["value"].sum().reset_index()

# SHOW FIRST 20 DAILY STEP TOTALS
print("\nDAILY STEPS BY SOURCE:")
print(daily_steps_by_source.head(20))

# SHOW DAILY STEP STATISTICS FOR EACH SOURCE
print("\nDAILY STEP STATISTICS BY SOURCE:")
print(daily_steps_by_source.groupby("source")["value"].describe())

# SHOW HOW MANY DAYS EACH SOURCE HAS STEP DATA
print("\nNUMBER OF DAILY STEP VALUES BY SOURCE:")
print(daily_steps_by_source.groupby("source")["date"].nunique())

###############################
# CREATE SEPARATE DAILY STEP TABLES FOR EACH DEVICE
apple_steps = daily_steps_by_source[daily_steps_by_source["source"] == "Cian’s Apple Watch"][["date", "value"]].copy()
iphone_steps = daily_steps_by_source[daily_steps_by_source["source"] == "Cian’s iPhone"][["date", "value"]].copy()

# RENAME THE STEP COLUMNS
apple_steps = apple_steps.rename(columns={"value": "apple_watch_steps"})
iphone_steps = iphone_steps.rename(columns={"value": "iphone_steps"})
# MERGE ONLY DAYS WHERE BOTH DEVICES HAVE STEP DATA
overlap_steps = pd.merge(apple_steps,iphone_steps,on="date",how="inner")

# SHOW NUMBER OF OVERLAPPING DAYS
print("\nNUMBER OF OVERLAPPING STEP DAYS:")
print(len(overlap_steps))
# SHOW FIRST 10 OVERLAPPING DAYS
print("\nOVERLAPPING STEP DATA:")
print(overlap_steps.head(10))
# CALCULATE DIFFERENCE BETWEEN DEVICES
overlap_steps["difference"] = (overlap_steps["apple_watch_steps"]- overlap_steps["iphone_steps"])
# SHOW DIFFERENCE STATISTICS
print("\nSTEP DIFFERENCE STATISTICS:")
print(overlap_steps["difference"].describe())
# CALCULATE CORRELATION BETWEEN THE TWO DEVICES
print("\nCORRELATION BETWEEN APPLE WATCH AND IPHONE STEPS:")
print(overlap_steps[["apple_watch_steps", "iphone_steps"]].corr())

###################################
#CHECK HOW OFTEN THESE DEVICES RECORD STEPS EACH DAY
# CHECK WHICH DEVICE RECORDED MORE STEPS EACH DAY
apple_higher = (overlap_steps["apple_watch_steps"]> overlap_steps["iphone_steps"]).sum()
iphone_higher = (overlap_steps["iphone_steps"]> overlap_steps["apple_watch_steps"]).sum()
same_steps = (overlap_steps["apple_watch_steps"]== overlap_steps["iphone_steps"]).sum()

print("\nDAYS APPLE WATCH RECORDED MORE STEPS:")
print(apple_higher)
print("\nDAYS IPHONE RECORDED MORE STEPS:")
print(iphone_higher)
print("\nDAYS BOTH RECORDED THE SAME STEPS:")
print(same_steps)

# CALCULATE ABSOLUTE DIFFERENCE BETWEEN DEVICES
overlap_steps["absolute_difference"] = (overlap_steps["apple_watch_steps"]- overlap_steps["iphone_steps"]).abs()
# SHOW THE 10 DAYS WITH THE BIGGEST DIFFERENCE
print("\n10 DAYS WITH BIGGEST STEP DIFFERENCES:")
print(overlap_steps.sort_values("absolute_difference", ascending=False).head(10))


# CONVERT DATE COLUMN INTO DATETIME
overlap_steps["date"] = pd.to_datetime(overlap_steps["date"])

plt.figure(figsize=(12, 6))
plt.plot(overlap_steps["date"],overlap_steps["apple_watch_steps"])
plt.title("Daily Apple Watch Steps Over Time")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.tight_layout()
plt.show()

# CREATE GRAPH OF IPHONE STEPS
plt.figure(figsize=(12, 6))
plt.plot(overlap_steps["date"],overlap_steps["iphone_steps"])
plt.title("Daily iPhone Steps Over Time")
plt.xlabel("Date")
plt.ylabel("Steps")
plt.tight_layout()
plt.show()