"""Practical 10: GroupBy and aggregation for department reporting."""
import pandas as pd

df = pd.DataFrame({
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan", "Meera"],
    "Department": ["IT", "HR", "IT", "Finance", "HR", "Finance"],
    "Salary": [30000, 35000, 40000, 32000, 45000, 38000],
})

print("Employee data:\n", df)

grouped = df.groupby("Department")

print("\nAverage salary by department:\n", grouped["Salary"].mean())
print("\nTotal salary by department:\n", grouped["Salary"].sum())
print("\nEmployee count by department:\n", grouped["Name"].count())

summary = grouped["Salary"].agg(
    Employee_Count="count",
    Average_Salary="mean",
    Total_Salary="sum",
    Minimum_Salary="min",
    Maximum_Salary="max",
)
print("\nDepartment summary:\n", summary.reset_index())
