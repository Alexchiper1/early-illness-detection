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
data["start_date"] = pd.to_datetime(
    data["start_date"],
    utc=True
)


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
