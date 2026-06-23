from crewai import Agent
from config.settings import LLM_MODEL

def create_guardrail_engineer():
    return Agent(
        role="Guardrail Engineer",
        goal="Recommend practical controls, refusals, disclaimers, and safer rewrite patterns.",
        backstory="You design LLM safety guardrails for enterprise AI systems.",
        verbose=True,
        allow_delegation=False,
        llm=LLM_MODEL,
    )
