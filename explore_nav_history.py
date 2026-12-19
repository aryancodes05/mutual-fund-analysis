
import pandas as pd

file_path = "data/raw/1788499983331-4389156d-02_nav_history.csv"

df = pd.read_csv(file_path)

print("\n========== NAV HISTORY OVERVIEW ==========")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 Rows:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())
