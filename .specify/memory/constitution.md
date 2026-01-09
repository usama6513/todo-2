<!--
Sync Impact Report:

- Version change: (none) -> 1.0.0
- List of modified principles:
    - `[PRINCIPLE_1_NAME]` -> "I. Spec-Driven Development"
    - `[PRINCIPLE_2_NAME]` -> "II. Agent Behavior Rules"
    - `[PRINCIPLE_3_NAME]` -> "III. Phase Governance"
    - `[PRINCIPLE_4_NAME]` -> "IV. Technology Constraints"
    - `[PRINCIPLE_5_NAME]` -> "V. Quality Principles"
- Added sections:
    - "Development Workflow"
    - "Compliance"
- Removed sections:
    - `[PRINCIPLE_6_NAME]`
- Templates requiring updates:
    - ✅ .specify/memory/constitution.md
    - ✅ .specify/templates/plan-template.md
- Follow-up TODOs: None.
-->
# Evolution of Todo Constitution

## Core Principles

### I. Spec-Driven Development
Spec-Driven Development is mandatory. No agent may write code without approved specs and tasks. All work must follow the hierarchy: Constitution -> Specs -> Plan -> Tasks -> Implement.

### II. Agent Behavior Rules
Agents are bound by the following rules: No manual coding by humans. No feature invention outside of the approved specification. No deviation from approved specifications. Refinement must occur at the spec level, not the code level.

### III. Phase Governance
Each development phase is strictly scoped by its corresponding specification. Features or functionalities designated for future phases must never be implemented in earlier phases. Architectural evolution is permissible only through updated specifications and architectural plans.

### IV. Technology Constraints
The project will adhere to the following technology stack: 
- Backend: Python with FastAPI and SQLModel. 
- Database: Neon DB. 
- Frontend (in later phases): Next.js. 
- Agent Framework: OpenAI Agents SDK, MCP. 
- Infrastructure (in later phases): Docker, Kubernetes, Kafka, Dapr.

### V. Quality Principles
The following principles guide all development: 
- Adherence to Clean Architecture. 
- Services should be stateless where required to ensure scalability and resilience. 
- Enforce a clear separation of concerns between different parts of the application. 
- All development must be cloud-native ready.

## Development Workflow

All development activities must strictly follow the Spec-Driven Development (SDD) process. The workflow is sequential and enforced: 
1. **Constitution**: The project is governed by this document. 
2. **Specification**: A detailed feature specification (`spec.md`) must be created and approved. 
3. **Plan**: An architectural plan (`plan.md`) must be derived from the spec. 
4. **Tasks**: Actionable, testable tasks (`tasks.md`) are created from the plan. 
5. **Implementation**: Agents implement code only after the preceding artifacts are approved.

## Compliance

Compliance with this constitution is mandatory. All code reviews and automated checks must validate adherence to its principles. Any deviation requires a formal amendment to this document.

## Governance

This Constitution is the supreme governing document for the 'Evolution of Todo' project and supersedes all other practices or conventions. Amendments require a formal proposal, review, and approval process. A migration plan must be provided for any changes affecting existing architecture or processes.

**Version**: 1.0.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-09