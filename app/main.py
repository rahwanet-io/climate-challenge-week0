import streamlit as st
import pandas as pd

st.title("Climate Dashboard")

# Load one dataset (start simple)
df = pd.read_csv("data/ethiopia_clean.csv")

# Widgets
countries = st.multiselect("Select Country", df["Country"].unique(), default=df["Country"].unique()[0])
year_range = st.slider("Year Range", 2015, 2026, (2015, 2026))

filtered = df[df["Country"].isin(countries)]

# Temperature trend
st.subheader("Temperature Trend")
st.line_chart(filtered.groupby("Month")["T2M"].mean())

# Precipitation boxplot (simple version)
st.subheader("Precipitation")
st.write(filtered[["PRECTOTCORR"]].describe())