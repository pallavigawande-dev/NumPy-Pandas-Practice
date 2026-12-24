"""Practical 8: Detecting and handling missing and duplicate data."""
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 101],
    "Name": ["Amit", "Priya", "Rahul", "Amit"],
    "Salary": [25000, np.nan, 35000, 25000],
    "Department": ["IT", "HR", None, "IT"],
})

print("Original data:\n", df)
print("\nMissing values per column:\n", df.isna().sum())
print("\nDuplicate rows:\n", df.duplicated().sum())

# Fill missing numeric values with the column median.
df["Salary"] = df["Salary"].fillna(df["Salary"].median())

# Fill missing text values.
df["Department"] = df["Department"].fillna("Unknown")

# Remove duplicate rows.
df = df.drop_duplicates()

# Normalize text values.
df["Name"] = df["Name"].str.strip().str.title()
df["Department"] = df["Department"].str.strip().str.title()

print("\nCleaned data:\n", df)
print("\nMissing values after cleaning:\n", df.isna().sum())
