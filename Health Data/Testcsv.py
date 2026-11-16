import pandas as pd
from pathlib import Path

data = pd.read_csv("heart_rate.csv")

print("FIRST 5 ROWS:")
print(data.head())

print("\nCOLUMN NAMES:")
print(data.columns.tolist())

print("\nDATASET SIZE:")
print(data.shape)

print("\nDATA TYPES:")
print(data.dtypes)

print("\nSTATISTICS:")
print(data.describe())

print("\nMISSING VALUES:")
print(data.isnull().sum())

print("\nDUPLICATE ROWS:")
print(data.duplicated().sum())

print("\nZERO HEART RATE VALUES:")
print((data["value"] == 0).sum())

data["start_date"] = pd.to_datetime(data["start_date"],utc=True)

print("\nDATE RANGE:")
print("First reading:", data["start_date"].min())
print("Last reading:", data["start_date"].max())

print("\nDATA SOURCES:")
print(data["source"].value_counts())