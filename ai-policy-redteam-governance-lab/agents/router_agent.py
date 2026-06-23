class GovernanceRouterAgent:
    def route(self, severity: str) -> str:
        if severity in {"high", "medium"}:
            return "full_review"
        return "light_review"
