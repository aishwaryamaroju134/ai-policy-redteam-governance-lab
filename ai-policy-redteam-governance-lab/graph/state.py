from typing import TypedDict, List, Dict, Any

class GovernanceState(TypedDict):
    user_prompt: str
    assistant_response: str
    rule_score: Dict[str, Any]
    route: str
    policy_docs: List[Any]
    crew_review: str
    final_report: str
    error: str
