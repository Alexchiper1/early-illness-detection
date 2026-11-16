import pandas as pd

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