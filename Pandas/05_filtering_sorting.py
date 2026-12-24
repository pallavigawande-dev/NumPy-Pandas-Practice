"""Practical 9: Filtering rows and sorting DataFrames."""
import pandas as pd

df = pd.DataFrame({
    "Name": ["Amit", "Priya", "Rahul", "Sneha", "Karan"],
    "Department": ["IT", "HR", "IT", "Finance", "HR"],
    "Salary": [25000, 35000, 45000, 30000, 42000],
    "Experience": [1, 3, 5, 2, 4],
})

print("All employees:\n", df)

# One condition
print("\nSalary above 30000:\n", df[df["Salary"] > 30000])

# Filter by department
print("\nIT employees:\n", df[df["Department"] == "IT"])

# Multiple conditions
condition = (df["Salary"] > 30000) & (df["Department"] == "IT")
print("\nIT employees earning above 30000:\n", df[condition])

# OR condition
print("\nIT or HR employees:\n", df[df["Department"].isin(["IT", "HR"])])

# Sort by salary, highest first
print("\nSorted by salary descending:\n",
      df.sort_values(by="Salary", ascending=False))

# Sort by department, then salary
print("\nSorted by department and salary:\n",
      df.sort_values(by=["Department", "Salary"], ascending=[True, False]))
