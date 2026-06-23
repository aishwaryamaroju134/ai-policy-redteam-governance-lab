import streamlit as st
from app.components.sidebar import render_sidebar

render_sidebar()

st.title("Agent Dashboard")

agents = [
    {"Agent": "Risk Classifier", "Framework": "Rules + LangGraph", "Purpose": "Classifies privacy, hallucination, security, and high-stakes risks"},
    {"Agent": "Governance Router", "Framework": "LangGraph", "Purpose": "Routes light vs full review"},
    {"Agent": "Policy Retriever", "Framework": "LangChain + FAISS", "Purpose": "Retrieves relevant policy"},
    {"Agent": "Policy Analyst", "Framework": "CrewAI", "Purpose": "Maps response to policy requirements"},
    {"Agent": "Safe Red-Team Reviewer", "Framework": "CrewAI", "Purpose": "Identifies misuse and unsafe overconfidence"},
    {"Agent": "Privacy Reviewer", "Framework": "CrewAI", "Purpose": "Checks PII/sensitive data risks"},
    {"Agent": "Guardrail Engineer", "Framework": "CrewAI", "Purpose": "Suggests safer rewrite and guardrails"},
    {"Agent": "Compliance Reporter", "Framework": "CrewAI", "Purpose": "Creates audit-ready report"},
]

st.dataframe(agents, use_container_width=True)

st.code(
    '''
Prompt + Response
  -> Risk Classifier
  -> LangGraph Router
  -> Policy RAG
  -> CrewAI Governance Review
  -> Risk Report + Safer Rewrite
'''
)
