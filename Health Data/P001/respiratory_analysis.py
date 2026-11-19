import pandas as pd
import matplotlib.pyplot as plt
# LOAD THE RESPIRATORY RATE CSV FILE
data = pd.read_csv("respiratory_rate.csv")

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

###############################################

#WHEN DATA WAS COLLECTED AND HOW MANY REDAINGS HAPPEN EACH DAY
# CONVERT START DATE INTO DATETIME FORMAT
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)
# CREATE A DATE-ONLY COLUMN
data["date"] = data["start_date"].dt.date

# SHOW FIRST AND LAST RESPIRATORY RATE READING
print("\nRESPIRATORY RATE DATE RANGE:")
print("First reading:", data["start_date"].min())
print("Last reading:", data["start_date"].max())
# SHOW NUMBER OF DIFFERENT DAYS WITH RESPIRATORY RATE DATA
print("\nNUMBER OF RESPIRATORY RATE DAYS:")
print(data["date"].nunique())

# COUNT HOW MANY RESPIRATORY RATE READINGS OCCUR EACH DAY
rr_readings_per_day = data.groupby("date").size()
print("\nRESPIRATORY RATE READINGS PER DAY STATISTICS:")
print(rr_readings_per_day.describe())
# SHOW DAYS WITH THE FEWEST RESPIRATORY RATE READINGS
print("\nLOWEST 10 DAYS BY NUMBER OF READINGS:")
print(rr_readings_per_day.sort_values().head(10))

#########################################################

#ONE DAILY RR VALUE
# CREATE ONE DAILY RESPIRATORY RATE VALUE USING THE MEAN
daily_rr = data.groupby("date")["value"].mean().reset_index()

# RENAME THE VALUE COLUMN
daily_rr = daily_rr.rename(columns={"value": "respiratory_rate"})
# SHOW FIRST 10 DAILY VALUES
print("\nDAILY RESPIRATORY RATE:")
print(daily_rr.head(10))
# SHOW NUMBER OF DAILY VALUES
print("\nNUMBER OF DAILY RESPIRATORY RATE VALUES:")
print(len(daily_rr))
# SHOW DAILY RESPIRATORY RATE STATISTICS
print("\nDAILY RESPIRATORY RATE STATISTICS:")
print(daily_rr["respiratory_rate"].describe())

#########################################################
#MISSING RR days
# CONVERT DATE COLUMN TO DATETIME
daily_rr["date"] = pd.to_datetime(daily_rr["date"])
# CREATE ALL EXPECTED DATES BETWEEN FIRST AND LAST READING
all_rr_dates = pd.date_range(start=daily_rr["date"].min(),end=daily_rr["date"].max(),freq="D")
# FIND MISSING RESPIRATORY RATE DATES
missing_rr_dates = all_rr_dates.difference( daily_rr["date"])

print("\nEXPECTED NUMBER OF RESPIRATORY RATE DAYS:")
print(len(all_rr_dates))
print("\nACTUAL NUMBER OF RESPIRATORY RATE DAYS:")
print(len(daily_rr))
print("\nNUMBER OF MISSING RESPIRATORY RATE DAYS:")
print(len(missing_rr_dates))
print("\nMISSING RESPIRATORY RATE DATES:")
print(missing_rr_dates)

"""
We see missing data around late may and it was confirmed that the individual
was not wearing the data during that time as he was abroad 
"""

daily_rr["date"] = pd.to_datetime(daily_rr["date"])
plt.figure(figsize=(12, 6))
plt.plot(daily_rr["date"], daily_rr["respiratory_rate"])
plt.title("Daily Respiratory Rate Over Time")
plt.xlabel("Date")
plt.ylabel("Respiratory Rate (breaths/min)")
plt.tight_layout()
plt.show()