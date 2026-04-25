
import numpy as np

# =========================
# 1. Array A
# =========================
A = np.arange(1, 21).reshape(4, 5)

print("A:\n", A)
print("dtype:", A.dtype)
print("ndim:", A.ndim)
print("shape:", A.shape)
print("size:", A.size)
print("itemsize:", A.itemsize)

B = A.reshape(5, 4)
print("\nB:\n", B)


# =========================
# 2. Broadcasting
# =========================
a = np.array([[0.,0.,0.],
              [10.,10.,10.],
              [20.,20.,20.],
              [30.,30.,30.]])

b = np.array([0., 1., 2.])

c = a + b
print("\nC:\n", c)

mask = (c >= 22)
print("\nMask:\n", mask)

print("\nCount >= 22:", np.sum(mask))


# =========================
# 3. Grades statistics
# =========================
grades = np.array([[87, 96, 70],
                   [100, 87, 90],
                   [94, 77, 90],
                   [100, 81, 82]])

print("\nSum:", np.sum(grades))
print("Min:", np.min(grades))
print("Max:", np.max(grades))
print("Mean:", np.mean(grades))
print("Std:", np.std(grades))
print("Var:", np.var(grades))

print("\nMean per column:", np.mean(grades, axis=0))
print("Mean per row:", np.mean(grades, axis=1))
print("Max per row:", np.max(grades, axis=1))


# =========================
# 4. 2x3 Array operations
# =========================
arr = np.array([[2, 4, 6],
                [1, 3, 5],
                [7, 9, 11]])

print("\nRow sums:", np.sum(arr, axis=1))
print("Column sums:", np.sum(arr, axis=0))
print("Overall mean:", np.mean(arr))


# =========================
# 5. Array operations
# =========================
A2 = np.array([[10, 20, 30],
               [40, 50, 60]])

B2 = np.array([1, 2, 3])

print("\nA + B:", A2 + B2)
print("A * 2:", A2 * 2)
print("A - 5:", A2 - 5)


# =========================
# 6. Index operations
# =========================
grades2 = np.array([[70, 85, 90],
                    [88, 76, 95],
                    [60, 80, 72]])

print("\nIndex of max value:", np.argmax(grades2))
print("Max index per row:", np.argmax(grades2, axis=1))
print("Min index per column:", np.argmin(grades2, axis=0))
