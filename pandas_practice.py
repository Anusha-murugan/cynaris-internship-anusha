
import pandas as pd

# Load the agriculture dataset
df = pd.read_csv(r"C:\Users\anush\Downloads\archive\India Agriculture Crop Production.csv")

# Display dataset information
print("Dataset loaded successfully!")
print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns)

print("\nData Types:")
print(df.dtypes)

print("Available Columns:")
print(df.columns.tolist())

print("\nFirst 10 Rows:")
print(df.head(10))
