from rag.retriever import retrieve
from services.gemini_service import generate_response

def recommend(query):

    docs = retrieve(query)

    context = ""

    for d in docs:
        context += f"""
        Title: {d['title']}
        Genre: {d['genre']}
        Description: {d['description']}
        """

    prompt = f"""
    You are a Netflix expert recommender.

    User Query:
    {query}

    Context:
    {context}

    Give top recommendations with reasoning.
    """

    return generate_response(prompt)