
import pandas as pd
import os

# Load both datasets
fund_master = pd.read_csv(
    "data/raw/1788499983024-b042c300-01_fund_master.csv"
)

nav_history = pd.read_csv(
    "data/raw/1788499983331-4389156d-02_nav_history.csv"
)

print("\n========== AMFI CODE VALIDATION ==========")

# Get unique AMFI codes from both datasets
master_codes = set(fund_master["amfi_code"].dropna().unique())

nav_codes = set(nav_history["amfi_code"].dropna().unique())

# Codes present in both datasets
matching_codes = master_codes.intersection(nav_codes)

# Codes in fund_master but missing from nav_history
missing_nav_codes = master_codes - nav_codes

# Codes in nav_history but missing from fund_master
unmatched_nav_codes = nav_codes - master_codes

# Display results
print("Total Fund Master Schemes:", len(master_codes))
print("Total Unique NAV Scheme Codes:", len(nav_codes))

print("\nMatching AMFI Codes:", len(matching_codes))

print("\nFund Master Codes Missing in NAV History:")
print(sorted(missing_nav_codes))

print("\nNAV Codes Missing in Fund Master:")
print(sorted(unmatched_nav_codes))

# Duplicate checks
print("\n========== DUPLICATE CHECK ==========")

print("Duplicate Fund Master Codes:",
      fund_master["amfi_code"].duplicated().sum())

print("Duplicate NAV Scheme Codes in Records:",
      nav_history["amfi_code"].duplicated().sum())

# Data quality status
print("\n========== DATA QUALITY SUMMARY ==========")

if len(missing_nav_codes) == 0:
    print("All Fund Master codes exist in NAV History.")
else:
    print("Some Fund Master codes are missing in NAV History.")

if len(unmatched_nav_codes) == 0:
    print("All NAV codes exist in Fund Master.")
else:
    print("Some NAV codes are not present in Fund Master.")

print("\nAMFI CODE VALIDATION COMPLETED!")
