import pandas as pd
import matplotlib.pyplot as plt

# LOAD THE HRV CSV FILE
data = pd.read_csv("hrv.csv")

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

#########################################################
#DATE RANGE + HOW MANY HRV READINGS HAPPEN PER DAY
# CONVERT START DATE INTO DATETIME FORMAT
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)
# CREATE A DATE-ONLY COLUMN
data["date"] = data["start_date"].dt.date

# SHOW FIRST AND LAST HRV READING
print("\nHRV DATE RANGE:")
print("First reading:", data["start_date"].min())
print("Last reading:", data["start_date"].max())
# SHOW NUMBER OF DIFFERENT DAYS WITH HRV DATA
print("\nNUMBER OF HRV DAYS:")
print(data["date"].nunique())
# CHECK HOW MANY HRV READINGS ARE RECORDED EACH DAY
hrv_readings_per_day = data.groupby("date").size()
print("\nHRV READINGS PER DAY STATISTICS:")
print(hrv_readings_per_day.describe())

print("\nLOWEST 10 DAYS BY NUMBER OF HRV READINGS:")
print(hrv_readings_per_day.sort_values().head(10))

##########################################################
#HRV VALUES PER DAY
# CREATE ONE DAILY HRV VALUE
daily_hrv = data.groupby("date")["value"].mean().reset_index()

# RENAME THE VALUE COLUMN
daily_hrv = daily_hrv.rename(columns={"value": "hrv"})
# SHOW FIRST 10 DAILY HRV VALUES
print("\nDAILY HRV:")
print(daily_hrv.head(10))
# SHOW NUMBER OF DAILY HRV VALUES
print("\nNUMBER OF DAILY HRV VALUES:")
print(len(daily_hrv))
# SHOW DAILY HRV STATISTICS
print("\nDAILY HRV STATISTICS:")
print(daily_hrv["hrv"].describe())


################################################################
# CONVERT DATE COLUMN TO DATETIME
daily_hrv["date"] = pd.to_datetime(daily_hrv["date"])

# CREATE ALL EXPECTED DATES BETWEEN FIRST AND LAST HRV READING
all_hrv_dates = pd.date_range(start=daily_hrv["date"].min(),end=daily_hrv["date"].max(),freq="D")
# FIND MISSING HRV DATES
missing_hrv_dates = all_hrv_dates.difference(daily_hrv["date"])

print("\nEXPECTED NUMBER OF HRV DAYS:")
print(len(all_hrv_dates))
print("\nACTUAL NUMBER OF HRV DAYS:")
print(len(daily_hrv))
print("\nNUMBER OF MISSING HRV DAYS:")
print(len(missing_hrv_dates))
print("\nMISSING HRV DATES:")
print(missing_hrv_dates)

"""
Enough coverage, we have 330 posisble days and 310 days with HRV with only 20 missing, Missing dates overlap ub Late may 
and showing that watch may not hav ebeen worn or data wasn't being collected.
"""

# CONVERT DATE COLUMN INTO DATETIME
daily_hrv["date"] = pd.to_datetime(daily_hrv["date"])

# CREATE GRAPH OF DAILY HRV OVER TIME
plt.figure(figsize=(12, 6))
plt.plot(daily_hrv["date"], daily_hrv["hrv"])
plt.title("Daily HRV Over Time")
plt.xlabel("Date")
plt.ylabel("HRV (ms)")
plt.tight_layout()
plt.show()