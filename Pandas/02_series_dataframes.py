"""Practical 6: Pandas Series, DataFrames, loc, iloc, and new columns."""
import pandas as pd

# A Series is a one-dimensional labeled data structure.
salary_series = pd.Series(
    [25000, 30000, 35000],
    index=["Amit", "Priya", "Rahul"],
    name="Salary",
)
print("Salary Series:\n", salary_series)
print("Priya's salary:", salary_series.loc["Priya"])

df = pd.DataFrame({
    "Name": ["Amit", "Priya", "Rahul"],
    "Salary": [25000, 30000, 35000],
})
print("\nDataFrame:\n", df)

# Select columns and rows
print("\nName column:\n", df["Name"])
print("\nFirst row using loc:\n", df.loc[0])
print("\nSecond row using iloc:\n", df.iloc[1])
print("\nFirst two rows and Name column:\n", df.loc[0:1, ["Name"]])

# Add and update columns
df["Bonus"] = df["Salary"] * 0.10
df["Annual_Salary"] = df["Salary"] * 12
df.loc[0, "Salary"] = 27000
print("\nUpdated DataFrame:\n", df)
