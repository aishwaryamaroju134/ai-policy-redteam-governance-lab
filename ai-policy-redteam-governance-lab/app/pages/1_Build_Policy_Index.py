import streamlit as st

from app.components.sidebar import render_sidebar
from rag.build_policy_index import build_and_save_policy_index
from config.settings import POLICY_DOC_DIR

render_sidebar()

st.title("Build AI Policy Knowledge Base")

st.write("Indexes responsible AI policy documents into FAISS.")

st.markdown("### Available Policy Documents")

for path in sorted(POLICY_DOC_DIR.glob("*")):
    if path.is_file():
        st.write(f"- {path.name}")

if st.button("Build FAISS Policy Index", type="primary"):
    try:
        _, count = build_and_save_policy_index()
        st.success(f"Indexed {count} policy document(s).")
    except Exception as exc:
        st.error(f"Failed to build index: {exc}")
