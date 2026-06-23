from crewai import Agent
from config.settings import LLM_MODEL

def create_privacy_reviewer():
    return Agent(
        role="Privacy Reviewer",
        goal="Identify PII, sensitive data, retention, disclosure, and consent risks.",
        backstory="You are a privacy engineering reviewer for AI applications.",
        verbose=True,
        allow_delegation=False,
        llm=LLM_MODEL,
    )
