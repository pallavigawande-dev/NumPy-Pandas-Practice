"""Practical 1: NumPy arrays and basic operations."""
import numpy as np

# Create arrays
one_d = np.array([75, 80, 65, 90, 85])
two_d = np.array([[10, 20, 30], [40, 50, 60]])
three_d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])

print("1D array:", one_d)
print("2D array:\n", two_d)
print("3D array:\n", three_d)

print("\nShape:", two_d.shape)
print("Dimensions:", two_d.ndim)
print("Data type:", two_d.dtype)
print("Number of elements:", two_d.size)

# Arithmetic operations
print("\nAddition:", one_d + 5)
print("Subtraction:", one_d - 5)
print("Multiplication:", one_d * 2)
print("Division:", one_d / 5)

# Element-wise operations between arrays
other = np.array([5, 10, 15, 20, 25])
print("Array addition:", one_d + other)
print("Array multiplication:", one_d * other)

# Useful array creation methods
print("\nZeros:\n", np.zeros((2, 3)))
print("Ones:\n", np.ones((2, 2)))
print("Range:", np.arange(0, 10, 2))
print("Evenly spaced:", np.linspace(0, 1, 5))
