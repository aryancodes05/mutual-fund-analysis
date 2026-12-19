
import requests
import pandas as pd
import os

# STEP 1: Define API URL
url = "https://api.mfapi.in/mf/125497"

# STEP 2: Create output folder
os.makedirs("data/raw", exist_ok=True)

try:

    # STEP 3: Send GET request
    print("Fetching HDFC Top 100 NAV data...")

    response = requests.get(url, timeout=30)

    # STEP 4: Check HTTP response
    response.raise_for_status()

    # STEP 5: Convert JSON response
    result = response.json()

    # STEP 6: Extract metadata
    metadata = result["meta"]

    print("\nFund Details:")
    print("Scheme Name:", metadata["scheme_name"])
    print("Scheme Code:", metadata["scheme_code"])
    print("Fund House:", metadata["fund_house"])

    # STEP 7: Extract NAV records
    nav_records = result["data"]

    # STEP 8: Convert records into DataFrame
    df = pd.DataFrame(nav_records)

    # STEP 9: Add scheme information
    df["scheme_code"] = metadata["scheme_code"]
    df["scheme_name"] = metadata["scheme_name"]

    # STEP 10: Save as CSV
    output_file = "data/raw/HDFC_Top_100_NAV.csv"

    df.to_csv(output_file, index=False)

    print("\nNAV data fetched successfully!")

    print("\nTotal NAV Records:", len(df))

    print("\nFirst Five Records:")
    print(df.head())

    print("\nLatest Available NAV Record:")
    print(df.iloc[0])

    print("\nCSV saved at:", output_file)

except requests.exceptions.RequestException as e:

    print("API Request Error:", e)

except (KeyError, ValueError) as e:

    print("Invalid API Response:", e)

except Exception as e:

    print("Unexpected Error:", e)
