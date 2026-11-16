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

print(data.columns.tolist())