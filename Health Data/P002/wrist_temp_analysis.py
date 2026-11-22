import pandas as pd
import matplotlib.pyplot as plt
# LOAD THE WRIST TEMPERATURE CSV FILE
data = pd.read_csv("wrist_temperature.csv")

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

##########################################
#ONE WRIST TEMP PER DAY
# CONVERT START DATE INTO DATETIME FORMAT
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)
# CREATE DATE-ONLY COLUMN
data["date"] = data["start_date"].dt.date

# SHOW WRIST TEMPERATURE DATE RANGE
print("\nWRIST TEMPERATURE DATE RANGE:")
print("First reading:", data["start_date"].min())
print("Last reading:", data["start_date"].max())

# SHOW NUMBER OF DIFFERENT DAYS WITH WRIST TEMPERATURE DATA
print("\nNUMBER OF WRIST TEMPERATURE DAYS:")
print(data["date"].nunique())

# CHECK HOW MANY TEMPERATURE READINGS OCCUR EACH DAY
print("\nREADINGS PER DAY:")
print(data.groupby("date").size().value_counts().sort_index())

# CREATE ONE WRIST TEMPERATURE VALUE PER DAY
daily_temp = data.groupby("date")["value"].mean().reset_index()
# RENAME THE VALUE COLUMN
daily_temp = daily_temp.rename(columns={"value": "wrist_temperature"})
# SHOW FIRST 10 DAILY VALUES
print("\nDAILY WRIST TEMPERATURE:")
print(daily_temp.head(10))
# SHOW NUMBER OF DAILY VALUES
print("\nNUMBER OF DAILY WRIST TEMPERATURE VALUES:")
print(len(daily_temp))
# SHOW DAILY WRIST TEMPERATURE STATISTICS
print("\nDAILY WRIST TEMPERATURE STATISTICS:")
print(daily_temp["wrist_temperature"].describe())

################################################
#MISSING TEMPS
# CONVERT DATE COLUMN TO DATETIME
daily_temp["date"] = pd.to_datetime(daily_temp["date"])

# CREATE ALL EXPECTED DATES BETWEEN FIRST AND LAST TEMPERATURE READING
all_temp_dates = pd.date_range(start=daily_temp["date"].min(),end=daily_temp["date"].max(),freq="D")

# FIND MISSING WRIST TEMPERATURE DATES
missing_temp_dates = all_temp_dates.difference(daily_temp["date"])

print("\nEXPECTED NUMBER OF WRIST TEMPERATURE DAYS:")
print(len(all_temp_dates))
print("\nACTUAL NUMBER OF WRIST TEMPERATURE DAYS:")
print(len(daily_temp))
print("\nNUMBER OF MISSING WRIST TEMPERATURE DAYS:")
print(len(missing_temp_dates))
print("\nMISSING WRIST TEMPERATURE DATES:")
print(missing_temp_dates)

daily_temp["date"] = pd.to_datetime(daily_temp["date"])
plt.figure(figsize=(12, 6))
plt.plot(daily_temp["date"], daily_temp["wrist_temperature"])
plt.title("Daily Wrist Temperature Over Time")
plt.xlabel("Date")
plt.ylabel("Wrist Temperature (°C)")
plt.tight_layout()
plt.show()