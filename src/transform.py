# src/transform.py
import pandas as pd

def clean_openaq(df):
    df = df.dropna(subset=["value","coordinates.latitude","coordinates.longitude"])
    df = df.rename(columns={
        "coordinates.latitude": "lat",
        "coordinates.longitude": "lon",
        "parameter": "pollutant",
        "value": "concentration",
        "unit": "unit",
        "date.utc": "utc"
    })
    df["utc"] = pd.to_datetime(df["utc"])
    return df

# Later you can resample / aggregate per station / city / day etc.
