"""Practical 3: NumPy broadcasting, reshaping, and combining arrays."""
import numpy as np

salaries = np.array([20000, 25000, 30000, 35000, 40000])

# Reshape a 1D array into a column (2D) array
salary_column = salaries.reshape(5, 1)
print("Reshaped salaries:\n", salary_column)
print("New shape:", salary_column.shape)

# Broadcasting: apply a scalar operation to every element
bonus = salaries * 0.10
updated_salary = salaries + 2000
print("\n10% bonus:", bonus)
print("Salary after fixed increment:", updated_salary)

# Broadcasting between compatible shapes
monthly = np.array([1000, 1500, 2000])
quarterly = monthly + np.array([[0], [500], [1000]])
print("\nBroadcasting result:\n", quarterly)

# Combine arrays
more_salaries = np.array([45000, 50000])
combined = np.concatenate((salaries, more_salaries))
print("\nConcatenated array:", combined)

# Split an array into parts
first_part, second_part = np.array_split(combined, 2)
print("Split part 1:", first_part)
print("Split part 2:", second_part)
