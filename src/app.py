# src/app.py   (Flask + simple Dash / Plotly / Folium example)
from flask import Flask, render_template, request
import pandas as pd
import folium

app = Flask(__name__)

df = pd.read_csv("data/processed/clean_openaq_fr.csv")  # or processed global data

@app.route("/")
def index():
    pollutant = request.args.get("pollutant", "pm25")
    df_f = df[df["pollutant"] == pollutant]

    m = folium.Map(location=[48.8566,2.3522], zoom_start=5)  # center on Europe by default

    for _, row in df_f.iterrows():
        folium.CircleMarker(
            location=(row.lat, row.lon),
            radius=3,
            color="red",
            fill=True,
            fill_opacity=0.7,
            popup=f"{row['location']} – {row['concentration']} {row['unit']}"
        ).add_to(m)

    map_html = m._repr_html_()
    return render_template("map.html", map_html=map_html)
