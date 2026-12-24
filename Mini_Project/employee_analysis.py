"""
Mini project: Employee Data Analysis using NumPy and Pandas.

Run:
    python Mini_Project/employee_analysis.py

Creates a sample CSV, cleans the data, performs analysis, and exports
a cleaned CSV plus a department summary CSV.
"""
from pathlib import Path
import numpy as np
import pandas as pd

output_dir = Path(__file__).resolve().parent
input_path = output_dir / "employees_input.csv"
cleaned_path = output_dir / "employees_cleaned.csv"
summary_path = output_dir / "department_summary.csv"

# Create sample input data. Records are fictional.
raw_data = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104, 105, 105],
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", None, None],
    "Salary": [30000, 35000, 40000, np.nan, 45000, 45000],
    "Experience_Years": [2, 3, 5, 1, 4, 4],
})
raw_data.to_csv(input_path, index=False)

print("1. Original employee records")
print(raw_data)

# Inspect missing and duplicate records.
print("\n2. Data quality check")
print("Missing values:\n", raw_data.isna().sum())
print("Duplicate rows:", raw_data.duplicated().sum())

# Clean missing data and duplicates.
df = raw_data.drop_duplicates().copy()
df["Salary"] = df["Salary"].fillna(df["Salary"].median())
df["Department"] = df["Department"].fillna("Unassigned")
df["Name"] = df["Name"].str.strip().str.title()

# Add calculated columns.
df["Annual_Salary"] = df["Salary"] * 12
df["Estimated_Bonus"] = df["Salary"] * 0.10

print("\n3. Cleaned employee records")
print(df)

# Filter and sort.
high_earners = df[df["Salary"] >= 35000].sort_values(
    by="Salary", ascending=False
)
print("\n4. Employees earning 35000 or more")
print(high_earners)

# NumPy statistical calculations.
salary_values = df["Salary"].to_numpy()
print("\n5. Salary statistics using NumPy")
print("Employee count:", salary_values.size)
print("Total monthly salary:", np.sum(salary_values))
print("Average monthly salary:", round(float(np.mean(salary_values)), 2))
print("Median monthly salary:", np.median(salary_values))
print("Highest monthly salary:", np.max(salary_values))
print("Lowest monthly salary:", np.min(salary_values))
print("Salary standard deviation:", round(float(np.std(salary_values)), 2))

# GroupBy aggregation.
department_summary = (
    df.groupby("Department")
      .agg(
          Employee_Count=("Employee_ID", "count"),
          Average_Salary=("Salary", "mean"),
          Total_Monthly_Salary=("Salary", "sum"),
          Highest_Salary=("Salary", "max"),
      )
      .reset_index()
)
print("\n6. Department-wise summary")
print(department_summary)

# Example merge with a department lookup table.
department_lookup = pd.DataFrame({
    "Department": ["IT", "HR", "Finance", "Unassigned"],
    "Department_Manager": ["Manager A", "Manager B", "Manager C", "Not Assigned"],
})
merged_data = pd.merge(df, department_lookup, on="Department", how="left")
print("\n7. Employee data merged with department details")
print(merged_data)

# Export results.
df.to_csv(cleaned_path, index=False)
department_summary.to_csv(summary_path, index=False)

print("\n8. Output files created")
print(input_path)
print(cleaned_path)
print(summary_path)
