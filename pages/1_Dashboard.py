import streamlit as st
import pandas as pd

st.title("📊 Netflix Dashboard")

df = pd.read_csv("data/netflix_titles.csv")

st.metric("Total Titles", len(df))
st.metric("Movies", len(df[df["type"] == "Movie"]))
st.metric("TV Shows", len(df[df["type"] == "TV Show"]))

st.write("Top 10 Genres")

st.bar_chart(df["genres"].value_counts().head(10))