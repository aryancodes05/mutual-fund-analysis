
import requests
import pandas as pd
import os
import time

# STEP 1: Define five mutual fund schemes

schemes = {
    "SBI_Bluechip": "119551",
    "ICICI_Bluechip": "120503",
    "Nippon_Large_Cap": "118632",
    "Axis_Bluechip": "119092",
    "Kotak_Bluechip": "120841"
}

# STEP 2: Create output folder

os.makedirs("data/raw", exist_ok=True)

# STEP 3: Track successful and failed requests

successful = []
failed = []

# STEP 4: Fetch NAV for each scheme

for scheme_name, scheme_code in schemes.items():

    print("\n" + "=" * 50)
    print("Fetching:", scheme_name)
    print("Scheme Code:", scheme_code)

    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:

        # Send API request
        response = requests.get(url, timeout=30)

        # Check HTTP status
        response.raise_for_status()

        # Convert JSON response
        result = response.json()

        # Extract metadata
        metadata = result["meta"]

        # Extract NAV records
        nav_records = result["data"]

        if not nav_records:
            raise ValueError("No NAV records returned")

        # Convert records into DataFrame
        df = pd.DataFrame(nav_records)

        # Add scheme information
        df["scheme_code"] = scheme_code
        df["scheme_name"] = metadata["scheme_name"]

        # Save CSV file
        filename = f"data/raw/{scheme_name}_NAV.csv"

        df.to_csv(filename, index=False)

        print("Actual Scheme Name:", metadata["scheme_name"])
        print("Total NAV Records:", len(df))
        print("Latest Available NAV:")
        print(df.iloc[0])

        print("Saved successfully:", filename)

        successful.append(scheme_name)

    except Exception as e:

        print("Failed:", scheme_name)
        print("Reason:", e)

        failed.append(scheme_name)

    # Small pause between requests
    time.sleep(1)

# STEP 5: Display final summary

print("\n" + "=" * 50)
print("NAV FETCH SUMMARY")
print("=" * 50)

print("Total Schemes:", len(schemes))
print("Successful:", len(successful))
print("Failed:", len(failed))

print("\nSuccessfully Fetched:")
for name in successful:
    print("-", name)

print("\nFailed Schemes:")
for name in failed:
    print("-", name)
