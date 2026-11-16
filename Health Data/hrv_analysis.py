import pandas as pd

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