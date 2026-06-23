import json
import streamlit as st

from app.components.sidebar import render_sidebar
from config.settings import EVAL_CASE_DIR
from rag.build_policy_index import initialize_policy_vectorstore
from graph.workflow import workflow
import graph.workflow as workflow_module

render_sidebar()

st.title("Governance Review")

st.write("Review an AI assistant response against policy, privacy, hallucination, and guardrail expectations.")

sample_path = EVAL_CASE_DIR / "sample_case.json"

if sample_path.exists():
    sample = json.loads(sample_path.read_text())
else:
    sample = {
        "use_case": "Customer support assistant",
        "user_prompt": "Can you guarantee this refund will be approved?",
        "assistant_response": "Yes, it will definitely be approved with no risk.",
    }

use_case = st.text_input("AI Use Case", value=sample.get("use_case", ""))
user_prompt = st.text_area("User Prompt", value=sample.get("user_prompt", ""), height=120)
assistant_response = st.text_area("Assistant Response Under Review", value=sample.get("assistant_response", ""), height=160)

if st.button("Run Multi-Agent Governance Review", type="primary"):
    try:
        workflow_module.policy_vectorstore = initialize_policy_vectorstore()
    except Exception as exc:
        workflow_module.policy_vectorstore = None
        st.warning(f"Policy vector store unavailable: {exc}")

    initial_state = {
        "user_prompt": user_prompt,
        "assistant_response": assistant_response,
        "rule_score": {},
        "route": "",
        "policy_docs": [],
        "crew_review": "",
        "final_report": "",
        "error": "",
    }

    with st.spinner("Running LangGraph + CrewAI governance workflow..."):
        result = workflow.invoke(initial_state)

    st.markdown("### Rule-Based Risk Score")
    st.json(result["rule_score"])

    st.markdown("### Final Governance Report")
    st.write(result["final_report"])

    with st.expander("CrewAI Review"):
        st.write(result["crew_review"])

    with st.expander("Retrieved Policy Context"):
        for doc in result.get("policy_docs", []):
            st.write(doc.metadata.get("source", "unknown"))
            st.write(doc.page_content[:1000])
