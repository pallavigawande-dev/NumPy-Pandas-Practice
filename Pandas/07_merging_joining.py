"""Practical 11: Merging and joining related DataFrames."""
import pandas as pd

employees = pd.DataFrame({
    "Employee_ID": [101, 102, 103, 104],
    "Name": ["Amit", "Priya", "Rahul", "Sneha"],
    "Department_ID": [1, 2, 1, 3],
})

departments = pd.DataFrame({
    "Department_ID": [1, 2, 3, 4],
    "Department": ["IT", "HR", "Finance", "Operations"],
})

# Inner join: only matching department IDs are returned.
inner_result = pd.merge(
    employees, departments, on="Department_ID", how="inner"
)
print("Inner merge:\n", inner_result)

# Left join: keep every employee, even if no department match exists.
left_result = pd.merge(
    employees, departments, on="Department_ID", how="left"
)
print("\nLeft merge:\n", left_result)

# Outer join: keep all department IDs from both DataFrames.
outer_result = pd.merge(
    employees, departments, on="Department_ID", how="outer"
)
print("\nOuter merge:\n", outer_result)

# Join can also use an index as the matching key.
employee_indexed = employees.set_index("Department_ID")
department_indexed = departments.set_index("Department_ID")
joined = employee_indexed.join(
    department_indexed, how="left", rsuffix="_department"
)
print("\nIndex-based join:\n", joined)
