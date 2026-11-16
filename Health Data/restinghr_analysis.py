import pandas as pd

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