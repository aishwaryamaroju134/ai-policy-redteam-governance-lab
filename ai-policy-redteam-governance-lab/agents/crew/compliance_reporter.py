from crewai import Agent
from config.settings import LLM_MODEL

def create_compliance_reporter():
    return Agent(
        role="Compliance Reporter",
        goal="Create a concise audit-ready governance report.",
        backstory="You convert AI risk findings into business-ready governance reports.",
        verbose=True,
        allow_delegation=False,
        llm=LLM_MODEL,
    )
