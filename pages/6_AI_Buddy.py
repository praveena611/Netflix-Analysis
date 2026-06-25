import streamlit as st
from rag.retriever import retrieve
from services.gemini_service import generate_response

st.title("🤖 Netflix Buddy")

if "chat" not in st.session_state:
    st.session_state.chat = []

user = st.chat_input("Ask me anything...")

if user:

    docs = retrieve(user)

    prompt = f"""
    User: {user}
    Context: {docs}
    """

    reply = generate_response(prompt)

    st.session_state.chat.append(("You", user))
    st.session_state.chat.append(("AI", reply))

for role, msg in st.session_state.chat:
    st.write(f"**{role}:** {msg}")