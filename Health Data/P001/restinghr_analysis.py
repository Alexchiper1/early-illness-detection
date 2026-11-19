import pandas as pd
import matplotlib.pyplot as plt

# LOAD THE RESTING HEART RATE CSV FILE
data = pd.read_csv("resting_heart_rate.csv")

# SHOW THE FIRST 5 ROWS
print("\nFIRST 5 ROWS:")
print(data.head())

# SHOW THE COLUMN NAMES
print("\nCOLUMN NAMES:")
print(data.columns.tolist())

# SHOW THE SIZE OF THE DATASET
print("\nDATASET SIZE:")
print(data.shape)

# SHOW THE DATA TYPE OF EACH COLUMN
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

# SHOW THE AVAILABLE DATA SOURCES
print("\nDATA SOURCES:")
print(data["source"].value_counts())

# CONVERT START DATE INTO DATETIME FORMAT
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)

# NORMALISE SOURCE NAMES
# SOME SOURCE NAMES MAY CONTAIN NON-BREAKING SPACES
data["source"] = (data["source"].str.replace("\u00a0", " ", regex=False).str.strip())

# KEEP ONLY APPLE WATCH RESTING HEART RATE DATA
apple_watch_rhr = data[data["source"] == "Cian’s Apple Watch"].copy()

# SHOW APPLE WATCH RESTING HEART RATE DATASET SIZE
print("\nAPPLE WATCH RHR DATASET SIZE:")
print(apple_watch_rhr.shape)

# SHOW FIRST AND LAST APPLE WATCH RESTING HEART RATE READING
print("\nAPPLE WATCH RHR DATE RANGE:")
print("First reading:", apple_watch_rhr["start_date"].min())
print("Last reading:", apple_watch_rhr["start_date"].max())

# CREATE A DATE-ONLY COLUMN
apple_watch_rhr["date"] = apple_watch_rhr["start_date"].dt.date

# CHECK HOW MANY DIFFERENT DAYS HAVE RESTING HEART RATE DATA
print("\nNUMBER OF RHR DAYS:")
print(apple_watch_rhr["date"].nunique())

# CHECK IF ANY DAYS HAVE MORE THAN ONE RESTING HEART RATE VALUE
print("\nREADINGS PER DAY:")
print(apple_watch_rhr.groupby("date").size().value_counts().sort_index())

# CREATE ONE RESTING HEART RATE VALUE PER DAY
daily_rhr = apple_watch_rhr.groupby("date")["value"].mean().reset_index()

# RENAME THE VALUE COLUMN
daily_rhr = daily_rhr.rename(columns={"value": "resting_hr"})

# SHOW FIRST 10 DAILY VALUES
print("\nDAILY RESTING HEART RATE:")
print(daily_rhr.head(10))

# SHOW NUMBER OF DAILY RHR VALUES
print("\nNUMBER OF DAILY RHR VALUES:")
print(len(daily_rhr))

# SHOW DAILY RHR STATISTICS
print("\nDAILY RHR STATISTICS:")
print(daily_rhr["resting_hr"].describe())

# CONVERT DATE COLUMN TO DATETIME
daily_rhr["date"] = pd.to_datetime(daily_rhr["date"])
all_rhr_dates = pd.date_range(start=daily_rhr["date"].min(),end=daily_rhr["date"].max(),freq="D")
missing_rhr_dates = all_rhr_dates.difference(daily_rhr["date"])

print("\nEXPECTED NUMBER OF RHR DAYS:")
print(len(all_rhr_dates))
print("\nACTUAL NUMBER OF RHR DAYS:")
print(len(daily_rhr))
print("\nNUMBER OF MISSING RHR DAYS:")
print(len(missing_rhr_dates))
print("\nMISSING RHR DATES:")
print(missing_rhr_dates)

# CREATE GRAPH OF DAILY RESTING HEART RATE OVER TIME
plt.figure(figsize=(12, 6))
plt.plot(daily_rhr["date"],daily_rhr["resting_hr"])

plt.title("Daily Resting Heart Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Resting Heart Rate (bpm)")
plt.tight_layout()
plt.show()