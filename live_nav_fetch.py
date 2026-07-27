import requests
import pandas as pd

# 5 AMFI Scheme Codes
schemes = {
    "SBI Bluechip": "119551",
    "ICICI Bluechip": "120503",
    "Nippon Large Cap": "118632",
    "Axis Bluechip": "119092",
    "Kotak Bluechip": "120841"
}

for name, code in schemes.items():
    url = f"https://api.mfapi.in/mf/{code}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        df = pd.DataFrame(data["data"])

        # Save each scheme as a separate CSV
        df.to_csv(f"data/raw/{name}.csv", index=False)

        print(f"{name} data fetched successfully!")
        print(df.head())
        print("-" * 50)

    else:
        print(f"Failed to fetch data for {name}")