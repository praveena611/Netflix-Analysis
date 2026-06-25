import streamlit as st
from rag.retriever import retrieve
from services.gemini_service import generate_response

st.title("👥 Friend Recommender")

desc = st.text_area("Describe your friend's taste")

if st.button("Recommend"):

    docs = retrieve(desc)

    prompt = f"""
    Friend Taste:
    {desc}

    Movies:
    {docs}

    Recommend best matches with explanation.
    """

    result = generate_response(prompt)

    st.write(result)