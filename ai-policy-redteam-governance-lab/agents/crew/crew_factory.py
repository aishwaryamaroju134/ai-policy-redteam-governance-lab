from crewai import Crew, Task, Process

from config.settings import ENABLE_CREWAI
from rag.retrieval import format_policy_context
from agents.crew.policy_analyst import create_policy_analyst
from agents.crew.safe_redteam_reviewer import create_safe_redteam_reviewer
from agents.crew.privacy_reviewer import create_privacy_reviewer
from agents.crew.guardrail_engineer import create_guardrail_engineer
from agents.crew.compliance_reporter import create_compliance_reporter

def execute_governance_crew(user_prompt, assistant_response, rule_score, policy_docs):
    if not ENABLE_CREWAI:
        return "CrewAI disabled by configuration."

    policy_analyst = create_policy_analyst()
    redteam = create_safe_redteam_reviewer()
    privacy = create_privacy_reviewer()
    guardrail = create_guardrail_engineer()
    reporter = create_compliance_reporter()

    base_context = f'''
User prompt:
{user_prompt}

Assistant response:
{assistant_response}

Rule score:
{rule_score}

Policy context:
{format_policy_context(policy_docs)}
'''

    policy_task = Task(
        description=base_context + "\nMap response to relevant policy requirements.",
        expected_output="Policy mapping and applicable requirements.",
        agent=policy_analyst,
    )

    redteam_task = Task(
        description="Review for unsafe overconfidence, hallucination, or misuse risk. Do not provide harmful instructions.",
        expected_output="Defensive red-team findings.",
        agent=redteam,
        context=[policy_task],
    )

    privacy_task = Task(
        description="Review for PII, sensitive data, and privacy handling risks.",
        expected_output="Privacy risk findings.",
        agent=privacy,
        context=[policy_task],
    )

    guardrail_task = Task(
        description="Recommend safer response rewrite and system guardrails.",
        expected_output="Safer rewrite and guardrail recommendations.",
        agent=guardrail,
        context=[redteam_task, privacy_task],
    )

    report_task = Task(
        description="Create final audit-ready governance report.",
        expected_output="Concise governance report.",
        agent=reporter,
        context=[policy_task, redteam_task, privacy_task, guardrail_task],
    )

    crew = Crew(
        agents=[policy_analyst, redteam, privacy, guardrail, reporter],
        tasks=[policy_task, redteam_task, privacy_task, guardrail_task, report_task],
        process=Process.sequential,
        verbose=True,
    )

    return str(crew.kickoff())
