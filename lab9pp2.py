
import numpy as np

# 1. Populate the table into a 2D Numpy Array
matrix = np.array([
    [5, 8, 2, 7],
    [1, 9, 4, 3],
    [6, 0, 11, 10],
    [12, 13, 14, 15]
])

print("1. Matrix Slicing:")
print("The second row:", matrix[1, :]) 
print("The third column:", matrix[:, 2]) 
print("Sub-table R2-R3 and C2-C3:")
print(matrix[1:3, 1:3]) 

# ---------------------------------------------------------
# 2. Student scores
scores = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [88, 92, 79],
    [55, 65, 72]
])

# العمليات المطلوبة
scores[:, 1] += 5
scores[0, :] = [100, 100, 100]
scores[:, 2] = 0

print("\n2. Updated Scores Matrix:")
print(scores)

# ---------------------------------------------------------
# 3. Matrix operations
A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])
v = np.array([2, 4])

print("\n3. Matrix Operations:")
print("Element-wise A*B:")
print(A * B)
print("Matrix multiplication A @ B:")
print(A @ B)
print("Broadcasting A * v:")
print(A * v)

# ---------------------------------------------------------
# 4. Random and Unique
np.random.seed(42)
rand_matrix = np.random.randint(-5, 6, size=(4, 4))
unique_vals, counts = np.unique(rand_matrix, return_counts=True)

a_array = np.array([[1, 0, 0], [1, 0, 0], [2, 3, 4]])
unique_rows = np.unique(a_array, axis=0)

print("\n4. Unique Values & Rows:")
print("Unique values:", unique_vals)
print("Counts:", counts)
print("Unique rows:\n", unique_rows)

# ---------------------------------------------------------
# 5. Sorting and Indices
x = np.array([2, 0, 1, 5, 4, 1, 9])
A_val = np.array([[3, 8, 1], [6, 2, 9]])

sorted_indices = np.argsort(x)
min_loc = np.unravel_index(A_val.argmin(), A_val.shape)

print("\n5. Sorting and Locations:")
print("Sorted x using indices:", x[sorted_indices])
print("Location of min in A:", min_loc)
print("Indices where x > 3:", np.where(x > 3))