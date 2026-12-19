
import pandas as pd
import os
import glob

# Step 1: Define the CSV folder
data_folder = "data/raw"

# Step 2: Find all CSV files
csv_files = glob.glob(os.path.join(data_folder, "*.csv"))

print("=" * 60)
print("MUTUAL FUND DATA INGESTION")
print("=" * 60)

print("Total CSV files found:", len(csv_files))

# Check expected number of datasets
if len(csv_files) != 10:
    print("WARNING: Expected 10 original CSV files.")

# Step 3: Load and inspect each CSV
for file in sorted(csv_files):

    print("\n" + "=" * 60)
    print("FILE NAME:", os.path.basename(file))
    print("=" * 60)

    try:
        # Read CSV file
        df = pd.read_csv(file, low_memory=False)

        # Dataset dimensions
        print("\n1. DATASET SHAPE:")
        print(df.shape)

        # Column names
        print("\n2. COLUMN NAMES:")
        print(df.columns.tolist())

        # Data types
        print("\n3. DATA TYPES:")
        print(df.dtypes)

        # First five rows
        print("\n4. FIRST FIVE ROWS:")
        print(df.head())

        # Missing values
        print("\n5. MISSING VALUES:")
        print(df.isnull().sum())

        # Duplicate records
        print("\n6. DUPLICATE ROWS:")
        print(df.duplicated().sum())

        # Basic numerical statistics
        print("\n7. NUMERICAL SUMMARY:")
        print(df.describe())

        print("\nDataset loaded successfully!")

    except Exception as e:
        print("Error loading file:", e)

print("\n" + "=" * 60)
print("DATA INGESTION COMPLETED")
print("=" * 60)
