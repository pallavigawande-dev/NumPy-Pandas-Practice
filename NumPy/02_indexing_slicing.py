"""Practical 2: NumPy indexing, slicing, and updating values."""
import numpy as np

employees = np.array([
    [101, 25000, 5],
    [102, 30000, 4],
    [103, 35000, 6],
    [104, 40000, 3],
])

# Columns represent Employee ID, Salary, and Experience (years).
print("Full array:\n", employees)
print("\nFirst employee:", employees[0])
print("Second employee salary:", employees[1, 1])
print("All salaries:", employees[:, 1])
print("First two employees:\n", employees[0:2, :])
print("Last employee:", employees[-1])
print("First two columns:\n", employees[:, 0:2])

# Update a value
employees[0, 1] = 27000
print("\nAfter updating first employee salary:\n", employees)

# Boolean indexing
high_salary = employees[employees[:, 1] >= 35000]
print("\nEmployees with salary >= 35000:\n", high_salary)
