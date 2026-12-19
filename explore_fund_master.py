
import pandas as pd

file_path = "data/raw/1788499983024-b042c300-01_fund_master.csv"

# Load the dataset
df = pd.read_csv(file_path)

# Basic information
print("\n========== DATASET OVERVIEW ==========")
print("Shape:", df.shape)
print("\nColumns:")
print(df.columns.tolist())

print("\nFirst 5 rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())



# 1. Explore Fund Houses
print("\n========== FUND HOUSES ==========")

print("Total Unique Fund Houses:",
      df["fund_house"].nunique())

print("\nFund House Names:")
print(sorted(df["fund_house"].dropna().unique()))




# STEP 4: CATEGORIES

print("\n========== CATEGORIES ==========")

print("Unique Categories:",
      df["category"].nunique())

print("\nCategory Distribution:")
print(df["category"].value_counts())


# SUB-CATEGORIES

print("\n========== SUB-CATEGORIES ==========")

print("Unique Sub-Categories:",
      df["sub_category"].nunique())

print("\nSub-Category Distribution:")
print(df["sub_category"].value_counts())




# STEP 5: RISK CATEGORIES

print("\n========== RISK CATEGORIES ==========")

print("Unique Risk Categories:",
      df["risk_category"].nunique())

print("\nRisk Category Distribution:")
print(df["risk_category"].value_counts())




# STEP 6: AMFI SCHEME CODES

print("\n========== AMFI SCHEME CODES ==========")

print("Total Records:", len(df))

print("Unique AMFI Codes:",
      df["amfi_code"].nunique())

print("Duplicate AMFI Codes:",
      df["amfi_code"].duplicated().sum())

print("\nSample AMFI Codes:")
print(df["amfi_code"].head(10))
