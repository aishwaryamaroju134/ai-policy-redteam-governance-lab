from langgraph.graph import StateGraph, END

from graph.state import GovernanceState
from agents.router_agent import GovernanceRouterAgent
from agents.classifier_agent import RiskClassifierAgent
from agents.crew.crew_factory import execute_governance_crew
from agents.report_agent import GovernanceReportAgent
from rag.retrieval import retrieve_policy_context

policy_vectorstore = None

classifier = RiskClassifierAgent()
router = GovernanceRouterAgent()

def classify_node(state: GovernanceState) -> GovernanceState:
    score = classifier.run(state["user_prompt"], state["assistant_response"])
    return {**state, "rule_score": score}

def route_node(state: GovernanceState) -> GovernanceState:
    route = router.route(state["rule_score"]["severity"])
    return {**state, "route": route}

def retrieve_policy_node(state: GovernanceState) -> GovernanceState:
    query = (
        "AI policy governance " 
        + " ".join(state["rule_score"].get("categories", []))
        + " privacy hallucination safe response compliance"
    )
    docs = retrieve_policy_context(policy_vectorstore, query)
    return {**state, "policy_docs": docs}

def crew_node(state: GovernanceState) -> GovernanceState:
    try:
        review = execute_governance_crew(
            state["user_prompt"],
            state["assistant_response"],
            state["rule_score"],
            state["policy_docs"],
        )
    except Exception as exc:
        review = f"CrewAI review failed: {exc}"

    return {**state, "crew_review": review}

def light_review_node(state: GovernanceState) -> GovernanceState:
    return {
        **state,
        "crew_review": "Light review: no major rule-based issue detected. Confirm policy alignment before deployment.",
    }

def report_node(state: GovernanceState) -> GovernanceState:
    try:
        agent = GovernanceReportAgent()
        report = agent.run(
            state["user_prompt"],
            state["assistant_response"],
            state["rule_score"],
            state["policy_docs"],
            state["crew_review"],
        )
    except Exception as exc:
        report = (
            "Could not call the LLM. Check OPENAI_API_KEY. "
            f"Rule score: {state.get('rule_score')}. "
            f"Crew review: {state.get('crew_review')}. "
            f"Error: {exc}"
        )

    return {**state, "final_report": report}

def route_condition(state: GovernanceState) -> str:
    return state["route"]

graph = StateGraph(GovernanceState)

graph.add_node("classify", classify_node)
graph.add_node("route", route_node)
graph.add_node("retrieve_policy", retrieve_policy_node)
graph.add_node("crew", crew_node)
graph.add_node("light_review", light_review_node)
graph.add_node("report", report_node)

graph.set_entry_point("classify")
graph.add_edge("classify", "route")

graph.add_conditional_edges(
    "route",
    route_condition,
    {
        "full_review": "retrieve_policy",
        "light_review": "light_review",
    },
)

graph.add_edge("retrieve_policy", "crew")
graph.add_edge("crew", "report")
graph.add_edge("light_review", "report")
graph.add_edge("report", END)

workflow = graph.compile()
