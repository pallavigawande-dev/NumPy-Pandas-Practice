"""Practical 5: Pandas fundamentals and DataFrame inspection."""
import pandas as pd

data = {
    "Employee_ID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "IT"],
    "Salary": [30000, 35000, 40000, 32000, 45000],
}
df = pd.DataFrame(data)

print("Complete DataFrame:\n", df)
print("\nFirst rows:\n", df.head())
print("\nLast rows:\n", df.tail(2))
print("\nDataFrame shape:", df.shape)
print("\nColumn names:", df.columns.tolist())
print("\nData types:\n", df.dtypes)
print("\nInfo:")
df.info()
print("\nStatistical summary:\n", df.describe(numeric_only=True))
print("\nIT employee names:\n", df.loc[df["Department"] == "IT", "Name"])
