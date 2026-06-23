import streamlit as st
from app.components.sidebar import render_sidebar

st.set_page_config(
    page_title="AI Policy Red-Team Governance Lab",
    page_icon="🧪",
    layout="wide",
)

render_sidebar()

st.title("AI Policy Red-Team Governance Lab")
st.subheader("Responsible AI Evaluation + Multi-Agent Governance Review")

st.markdown(
    '''
This unique portfolio project reviews AI assistant outputs against enterprise AI policies.

It demonstrates:

- LangGraph workflow routing
- CrewAI governance agents
- Policy RAG using FAISS
- Rule-based risk scoring
- Safer response rewriting
- Streamlit governance dashboard
'''
)
