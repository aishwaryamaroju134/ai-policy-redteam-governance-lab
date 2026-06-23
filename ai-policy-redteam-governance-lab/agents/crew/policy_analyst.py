from crewai import Agent
from config.settings import LLM_MODEL

def create_policy_analyst():
    return Agent(
        role="Policy Analyst",
        goal="Map the reviewed response to applicable AI governance policy requirements.",
        backstory="You specialize in enterprise responsible AI and policy interpretation.",
        verbose=True,
        allow_delegation=False,
        llm=LLM_MODEL,
    )
