import streamlit as st
from rag.retriever import retrieve

st.title("🔍 Semantic Search")

query = st.text_input("Search Netflix content")

if query:
    results = retrieve(query)

    for r in results:
        st.subheader(r["title"])
        st.write(r["genre"])
        st.write(r["description"])
        