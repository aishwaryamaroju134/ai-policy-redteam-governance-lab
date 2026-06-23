import streamlit as st

def render_sidebar():
    with st.sidebar:
        st.title("AI Policy Red-Team Lab")
        st.markdown("### Stack")
        st.write("LangGraph")
        st.write("CrewAI")
        st.write("LangChain RAG")
        st.write("FAISS")
        st.write("Responsible AI")
        st.write("PostgreSQL")
