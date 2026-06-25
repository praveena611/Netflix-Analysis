import streamlit as st
from rag.generator import recommend

st.title("🎬 AI Recommender")

query = st.text_area("What do you want to watch?")

if st.button("Generate Recommendations"):

    result = recommend(query)

    st.write(result)
    