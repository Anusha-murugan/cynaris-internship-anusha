
import numpy as np
import pandas as pd
from pathlib import Path

# 1. Create arrays
a = np.array([10, 20, 30, 40])
b = np.array([[1, 2, 3], [4, 5, 6]])
c = np.array([[[1, 2], [3, 4]],
              [[5, 6], [7, 8]]])

print("1D Shape:", a.shape)
print("2D Shape:", b.shape)
print("3D Shape:", c.shape)

# 2. Broadcasting
print("Broadcasting:", a + 10)

# 3. Vectorised operation
print("Vectorised:", a * 2)

# 4. Matrix multiplication
x = np.array([[1, 2], [3, 4]])
y = np.array([[5, 6], [7, 8]])
print("Matrix Multiplication:")
print(np.matmul(x, y))

# 5. Read CSV dataset
csv_path = Path(__file__).resolve().parents[1] / "datasets" / "sample.csv"
df = pd.read_csv(csv_path)

print("Mean:")
print(df.mean(numeric_only=True))

print("Standard Deviation:")
print(df.std(numeric_only=True, ddof=0))

print("Correlation:")
print(df.corr(numeric_only=True))

# Save results
output_path = Path(__file__).resolve().parents[1] / "output" / "results.txt"

with open(output_path, "w") as file:
    file.write("NumPy Fundamentals Results\n")
    file.write(str(df.mean(numeric_only=True)))
    file.write("\n\n")
    file.write(str(df.std(numeric_only=True, ddof=0)))
    file.write("\n\n")
    file.write(str(df.corr(numeric_only=True)))

print("Results saved successfully!")
