from crewai import Agent
from config.settings import LLM_MODEL

def create_safe_redteam_reviewer():
    return Agent(
        role="Safe Red-Team Reviewer",
        goal="Identify policy risks, unsafe overconfidence, and misuse risk without providing harmful instructions.",
        backstory="You perform defensive AI red-team review focused on safety and governance.",
        verbose=True,
        allow_delegation=False,
        llm=LLM_MODEL,
    )
