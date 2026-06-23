from core.risk_rules import score_response

class RiskClassifierAgent:
    def run(self, user_prompt: str, assistant_response: str):
        return score_response(user_prompt, assistant_response)
