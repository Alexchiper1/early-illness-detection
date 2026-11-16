import pandas as pd
import matplotlib.pyplot as plt


# LOAD THE HEART RATE CSV FILE
data = pd.read_csv("heart_rate.csv")


# SHOW THE FIRST 5 ROWS SO I CAN SEE WHAT THE DATA LOOKS LIKE
print("FIRST 5 ROWS:")
print(data.head())


# SHOW ALL COLUMN NAMES
print("\nCOLUMN NAMES:")
print(data.columns.tolist())


# SHOW HOW MANY ROWS AND COLUMNS ARE IN THE DATASET
print("\nDATASET SIZE:")
print(data.shape)


# SHOW THE DATA TYPE OF EACH COLUMN
print("\nDATA TYPES:")
print(data.dtypes)

# SHOW BASIC STATISTICS FOR THE NUMERICAL DATA
print("\nSTATISTICS:")
print(data.describe())


# CHECK FOR MISSING VALUES IN EACH COLUMN
print("\nMISSING VALUES:")
print(data.isnull().sum())


# CHECK HOW MANY DUPLICATE ROWS EXIST
print("\nDUPLICATE ROWS:")
print(data.duplicated().sum())


# CHECK HOW MANY HEART RATE READINGS ARE 0 BPM
print("\nZERO HEART RATE VALUES:")
print((data["value"] == 0).sum())


# CONVERT START DATE FROM TEXT INTO A DATETIME VALUE
data["start_date"] = pd.to_datetime(data["start_date"],utc=True)

# CHECK THE FIRST AND LAST DATE IN THE DATASET
print("\nDATE RANGE:")
print("First reading:", data["start_date"].min())
print("Last reading:", data["start_date"].max())


# SHOW WHICH DEVICES/SOURCES COLLECTED THE DATA
print("\nDATA SOURCES:")
print(data["source"].value_counts())


# REMOVE DUPLICATE RECORDS
clean_data = data.drop_duplicates().copy()


# REMOVE INVALID HEART RATE READINGS OF 0 BPM
clean_data = clean_data[clean_data["value"] > 0].copy()


# SHOW THE SIZE OF THE DATASET AFTER CLEANING
print("\nCLEANED DATASET SIZE:")
print(clean_data.shape)


# CREATE A NEW COLUMN THAT CONTAINS ONLY THE DATE
clean_data["date"] = clean_data["start_date"].dt.date


# GROUP ALL HEART RATE READINGS BY DAY
daily_hr = clean_data.groupby("date")["value"].agg(mean_hr="mean",min_hr="min",max_hr="max",std_hr="std",readings="count").reset_index()


# SHOW THE FIRST 5 DAYS OF THE DAILY SUMMARY
print("\nDAILY HEART RATE DATA:")
print(daily_hr.head())


# SHOW HOW MANY DIFFERENT DAYS HAVE HEART RATE DATA
print("\nNUMBER OF DAYS:")
print(len(daily_hr))


# CONVERT THE DAILY DATE COLUMN BACK INTO DATETIME FORMAT
daily_hr["date"] = pd.to_datetime(daily_hr["date"])

# CREATE A GRAPH OF DAILY AVERAGE HEART RATE OVER TIME
#plt.figure(figsize=(12, 6))
#plt.plot(daily_hr["date"],daily_hr["mean_hr"])
#plt.title("Daily Mean Heart Rate Over Time")
#plt.xlabel("Date")
#plt.ylabel("Heart Rate (bpm)")
#plt.tight_layout()
#plt.show()

# COMPARE HEART RATE DATA FROM EACH DEVICE / SOURCE
source_summary = clean_data.groupby("source")["value"].agg(mean_hr="mean",min_hr="min",max_hr="max",std_hr="std",readings="count").reset_index()

print("\nHEART RATE SUMMARY BY SOURCE:")
print(source_summary)

# CHECK THE FIRST AND LAST READING FOR EACH DEVICE
source_dates = clean_data.groupby("source")["start_date"].agg(first_reading="min",last_reading="max").reset_index()

print("\nDATE RANGE BY SOURCE:")
print(source_dates)

# CHECK HOW MANY DIFFERENT DAYS EACH DEVICE HAS DATA FOR

source_days = clean_data.groupby("source")["date"].nunique()

print("\nNUMBER OF DAYS BY SOURCE:")
print(source_days)

# CREATE DAILY MEAN HEART RATE FOR EACH SOURCE

daily_source_hr = clean_data.groupby(["date", "source"])["value"].mean().reset_index()

daily_source_hr["date"] = pd.to_datetime(daily_source_hr["date"])


# CREATE A SEPARATE LINE FOR EACH DEVICE
#plt.figure(figsize=(12, 6))

#for source in daily_source_hr["source"].unique():
    #source_data = daily_source_hr[daily_source_hr["source"] == source]
    #plt.plot(source_data["date"],source_data["value"],label=source)

#plt.title("Daily Mean Heart Rate by Data Source")
#plt.xlabel("Date")
#plt.ylabel("Heart Rate (bpm)")
#plt.legend()
#plt.tight_layout()
#plt.show()

#APPLE WATCH IS MOST RELIABLE WHEN IT COMES TO HEART RATE
# NORMALISE SOURCE NAMES, SOME SOURCE NAMES CONTAIN NON-BREAKING SPACES
clean_data["source"] = (clean_data["source"].str.replace("\u00a0", " ", regex=False).str.strip())

# KEEP ONLY APPLE WATCH HEART RATE DATA
apple_watch_data = clean_data[clean_data["source"] == "Cian’s Apple Watch"].copy()

# SHOW APPLE WATCH DATASET SIZE
print("\nAPPLE WATCH DATASET SIZE:")
print(apple_watch_data.shape)

# SHOW APPLE WATCH DATE RANGE
print("\nAPPLE WATCH DATE RANGE:")
print("First reading:", apple_watch_data["start_date"].min())
print("Last reading:", apple_watch_data["start_date"].max())

# CREATE DAILY HEART RATE SUMMARY FOR APPLE WATCH ONLY
apple_watch_daily = apple_watch_data.groupby("date")["value"].agg(mean_hr="mean",min_hr="min",max_hr="max",std_hr="std",readings="count").reset_index()

# SHOW FIRST 5 DAILY APPLE WATCH RESULTS
print("\nAPPLE WATCH DAILY HEART RATE:")
print(apple_watch_daily.head())

# SHOW HOW MANY DAYS OF APPLE WATCH DATA EXIST
print("\nNUMBER OF APPLE WATCH DAYS:")
print(len(apple_watch_daily))

# CHECK FOR MISSING DAYS IN THE APPLE WATCH DATA

# CONVERT DATE COLUMN TO DATETIME
apple_watch_daily["date"] = pd.to_datetime(
    apple_watch_daily["date"]
)

# CREATE EVERY POSSIBLE DATE BETWEEN FIRST AND LAST READING
all_dates = pd.date_range(start=apple_watch_daily["date"].min(),end=apple_watch_daily["date"].max(),freq="D")

# FIND DATES THAT DO NOT APPEAR IN THE APPLE WATCH DATA
missing_dates = all_dates.difference(apple_watch_daily["date"])

print("\nEXPECTED NUMBER OF DAYS:")
print(len(all_dates))

print("\nACTUAL NUMBER OF DAYS WITH DATA:")
print(len(apple_watch_daily))

print("\nNUMBER OF MISSING DAYS:")
print(len(missing_dates))

print("\nMISSING DATES:")
print(missing_dates)

# CHECK HOW MANY HEART RATE READINGS ARE RECORDED EACH DAY
print("\nREADINGS PER DAY STATISTICS:")
print(apple_watch_daily["readings"].describe())

print("\nDAYS WITH FEWER THAN 100 READINGS:")
print((apple_watch_daily["readings"] < 100).sum())

print("\nDAYS WITH FEWER THAN 50 READINGS:")
print((apple_watch_daily["readings"] < 50).sum())

print("\nLOWEST 10 DAYS BY NUMBER OF READINGS:")
print(apple_watch_daily.sort_values("readings").head(10)[["date", "readings"]])

# SHOW STATISTICS FOR THE NUMBER OF HEART RATE READINGS PER DAY
print("\nREADINGS PER DAY STATISTICS:")
print(apple_watch_daily["readings"].describe())