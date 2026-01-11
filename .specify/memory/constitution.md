<!--
Sync Impact Report:

- Version change: 1.0.0 -> 1.1.0
- List of modified principles:
    - "IV. Technology Constraints"
- Added sections: None
- Removed sections: None
- Templates requiring updates:
    - ✅ .specify/memory/constitution.md
    - ⚠ .specify/templates/plan-template.md (Needs check for tech stack references)
    - ⚠ .specify/templates/spec-template.md (Needs check for tech stack references)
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
The project's technology stack is strictly governed by the current development phase. No technologies from a future phase may be used in a current phase.

**Phase I: Console Application**
- **Scope:** In-memory console application.
- **Technology:** Standard Python libraries only.
- **Rules:** No external databases, APIs, or web frontends.

**Phase II: Full-Stack Web Application**
- **Scope:** Introduce a web-based user interface and persistent storage.
- **Backend:** Python REST API.
- **Database:** Neon Serverless PostgreSQL.
- **ORM/Data Layer:** SQLModel or equivalent.
- **Frontend:** Next.js (React, TypeScript).
- **Authentication:** Better Auth (signup/signin).
- **Architecture:** Full-stack web application.

**Phase III and Later: Advanced Infrastructure**
- **Scope:** Advanced cloud infrastructure, agents, AI, and orchestration.
-- **Technology:** To be defined in a future amendment.
- **Rules:** No AI or agent frameworks are permitted until this phase.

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

**Version**: 1.1.0 | **Ratified**: 2026-01-09 | **Last Amended**: 2026-01-10