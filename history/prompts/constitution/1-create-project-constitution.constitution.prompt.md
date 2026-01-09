---
id: 1
title: Create Project Constitution
stage: constitution
date: 2026-01-09
surface: agent
model: gemini
feature: none
branch: main
user: {{USER}}
command: /sp.constitution Create a single global constitution for the entire "Evolution of Todo" project covering Phase I through Phase V. This constitution must define: 1. Spec-Driven Development as mandatory - No agent may write code without approved specs and tasks - All work must follow: Constitution → Specs → Plan → Tasks → Implement 2. Agent Behavior Rules - No manual coding by humans - No feature invention - No deviation from approved specifications - Refinement must occur at spec level, not code level 3. Phase Governance - Each phase is strictly scoped by its specification - Future-phase features must never leak into earlier phases - Architecture may evolve only through updated specs and plans 4. Technology Constraints - Python for backend - Next.js for frontend (later phases) - FastAPI, SQLModel, Neon DB - OpenAI Agents SDK, MCP - Docker, Kubernetes, Kafka, Dapr (later phases) 5. Quality Principles - Clean architecture - Stateless services where required - Clear separation of concerns - Cloud-native readiness This constitution must remain stable across all phases and act as the supreme governing document for all agents.
labels: ["constitution", "governance"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
tests:
 - none
---

## Prompt

/sp.constitution Create a single global constitution for the entire "Evolution of Todo" project
covering Phase I through Phase V.

This constitution must define:

1. Spec-Driven Development as mandatory
   - No agent may write code without approved specs and tasks
   - All work must follow: Constitution → Specs → Plan → Tasks → Implement

2. Agent Behavior Rules
   - No manual coding by humans
   - No feature invention
   - No deviation from approved specifications
   - Refinement must occur at spec level, not code level

3. Phase Governance
   - Each phase is strictly scoped by its specification
   - Future-phase features must never leak into earlier phases
   - Architecture may evolve only through updated specs and plans

4. Technology Constraints
   - Python for backend
   - Next.js for frontend (later phases)
   - FastAPI, SQLModel, Neon DB
   - OpenAI Agents SDK, MCP
   - Docker, Kubernetes, Kafka, Dapr (later phases)

5. Quality Principles
   - Clean architecture
   - Stateless services where required
   - Clear separation of concerns
   - Cloud-native readiness

This constitution must remain stable across all phases
and act as the supreme governing document for all agents.

## Response snapshot

Created the project constitution at `.specify/memory/constitution.md` and updated the plan template at `.specify/templates/plan-template.md`. The constitution is version 1.0.0 and includes the five core principles you defined.

## Outcome

- ✅ Impact: null
- 🧪 Tests: null
- 📁 Files: null
- 🔁 Next prompts: null
- 🧠 Reflection: null

## Evaluation notes (flywheel)

- Failure modes observed: null
- Graders run and results (PASS/FAIL): null
- Prompt variant (if applicable): null
- Next experiment (smallest change to try): null
