"""Practical 4: NumPy mathematical and statistical functions."""
import numpy as np

salary = np.array([25000, 30000, 35000, 40000, 45000])

print("Salaries:", salary)
print("Total salary:", np.sum(salary))
print("Mean salary:", np.mean(salary))
print("Median salary:", np.median(salary))
print("Standard deviation:", np.std(salary))
print("Maximum salary:", np.max(salary))
print("Minimum salary:", np.min(salary))
print("Sorted salaries:", np.sort(salary))

# Percentiles
print("25th percentile:", np.percentile(salary, 25))
print("75th percentile:", np.percentile(salary, 75))

# Axis-based calculations
department_salaries = np.array([
    [25000, 30000, 35000],
    [40000, 45000, 50000],
])
print("\nDepartment salary data:\n", department_salaries)
print("Total by row:", np.sum(department_salaries, axis=1))
print("Average by column:", np.mean(department_salaries, axis=0))
