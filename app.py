from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Rainfall Forecast", layout="wide")

csv_path = Path(__file__).parent / "outputs" / "forecast_2020_07_to_2021_06.csv"
data = pd.read_csv(csv_path, parse_dates=["month"])

st.title("Rainfall forecast: July 2020 to June 2021")
st.caption("Changi Climate Station, Singapore. Data: National Environment Agency.")

options = {"Monthly total": "total_rainfall",
           "Heaviest single day": "maximum_rainfall_in_a_day"}
label = st.radio("What to show", list(options), horizontal=True)
col = options[label]

names = data["month"].dt.strftime("%B %Y").tolist()
chosen = st.selectbox("Month", names)
row = data.iloc[names.index(chosen)]

left, right = st.columns(2)
left.metric("Typical value", f"{row[col]:.0f} mm")
right.metric("Likely range", f"{row[col + '_low']:.0f} to {row[col + '_high']:.0f} mm")

base = alt.Chart(data).encode(x=alt.X("yearmonth(month):T", title="Month"))
band = base.mark_area(opacity=0.25).encode(
    y=alt.Y(f"{col}_low:Q", title="Rainfall (mm)"), y2=f"{col}_high:Q")
line = base.mark_line(point=True).encode(y=f"{col}:Q")
st.altair_chart(band + line)

with st.expander("How accurate is this?"):
    st.markdown("""
| Check (MAE in mm, lower is better) | Monthly total | Heaviest day |
|---|---|---|
| 20 test years, 1999-2019 | 72.3 | 22.2 |
| Final test, 2019-2020 | 88.9 | 17.2 |

The range is built to hold about 80% of months. Unusually wet or dry months
cannot be predicted from past rainfall alone.
""")

st.download_button("Download forecast (CSV)", data.to_csv(index=False), "rainfall_forecast.csv")