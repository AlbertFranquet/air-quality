# src/ingest.py
import requests
import pandas as pd
import time

BASE_URL = "https://api.openaq.org/v3/measurements"

def fetch_openaq(country=None, limit=10000, page=1, parameter="pm25"):
    params = {
        "parameter": parameter,
        "limit": limit,
        "page": page
    }
    if country:
        params["country"] = country
    resp = requests.get(BASE_URL, params=params)
    resp.raise_for_status()
    data = resp.json()
    df = pd.json_normalize(data["results"])
    return df

if __name__ == "__main__":
    df = fetch_openaq(country="FR", limit=1000)
    df.to_csv("data/raw/openaq_fr.csv", index=False)
