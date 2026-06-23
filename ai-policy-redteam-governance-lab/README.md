# AI Policy Red-Team Governance Lab

A unique portfolio project for AI Governance, Responsible AI, and LLM Risk Management.

Most people build RAG chatbots. This project is different: it evaluates AI assistant responses against internal AI policies using multi-agent red-team review, policy RAG, and governance scoring.

## Stack

- LangGraph workflow orchestration
- CrewAI red-team/governance agent team
- LangChain RAG over AI policy documents
- OpenAI GPT-4o
- FAISS vector store
- Streamlit UI
- PostgreSQL audit logging
- Docker deployment

## What It Does

The system takes an AI app use case, user prompt, and assistant response. It then:

1. Classifies the risk category.
2. Retrieves relevant AI governance policy.
3. Runs a CrewAI governance review:
   - Policy Analyst
   - Safe Red-Team Reviewer
   - Privacy Reviewer
   - Guardrail Engineer
   - Compliance Reporter
4. Produces a risk score, issues found, and safer rewrite.

## Safe Scope

This project is for defensive governance evaluation only. It does not generate harmful instructions or bypass guidance. It focuses on safe categories such as privacy leakage, hallucination risk, unsupported claims, PII handling, and policy compliance.

## Architecture

```text
Prompt + Response
   |
   v
LangGraph Risk Classifier
   |
   v
Policy RAG Retrieval
   |
   v
CrewAI Governance Review
   |
   v
Risk Score + Safer Rewrite + Audit Report
```

## Setup

```bash
cp .env.example .env
# add OPENAI_API_KEY
docker compose up --build
```

Open:

```text
http://localhost:8501
```

## Resume Bullet

Built an AI Policy Red-Team Governance Lab using LangGraph, CrewAI, LangChain, GPT-4o, FAISS, PostgreSQL, and Streamlit to evaluate LLM outputs against enterprise AI policies, identify privacy and hallucination risks, and generate safer response recommendations.

## LinkedIn Post

See `docs/linkedin_post.md`.
