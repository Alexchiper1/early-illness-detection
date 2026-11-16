import pandas as pd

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

