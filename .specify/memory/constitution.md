<!--
SYNC IMPACT REPORT
Version change: N/A (initial version) → 1.0.0
Added principles:
- Spec-Driven Development Mandatory
- Agent Behavior Rules
- Phase Governance
- Technology Constraints
- Quality Principles
- Phase I Required Features
Added sections:
- Scope Constraints
- Implementation Standards
Templates requiring updates: All checked, no changes needed
- .specify/templates/plan-template.md ✅ No specific constitution references to update
- .specify/templates/spec-template.md ✅ No specific constitution references to update
- .specify/templates/tasks-template.md ✅ No specific constitution references to update
- .qwen/commands/sp.constitution.toml ✅ No specific constitution references to update
No files flagged for manual follow-up
No placeholders deferred
-->

# Evolution of Todo Constitution

## Core Principles

### Spec-Driven Development Mandatory
No agent may write code without approved specs and tasks. All work must follow: Constitution → Specs → Plan → Tasks → Implement. Refinement must occur at spec level, not code level.

### Agent Behavior Rules
No manual coding by humans. No feature invention. No deviation from approved specifications. Agents must reject any request that violates this constitution.

### Phase Governance
Each phase is strictly scoped by its specification. Future-phase features must never leak into earlier phases. Architecture may evolve only through updated specs and plans.

### Technology Constraints
Python 3.13+ for backend. UV for package management. Spec-kit Plus for development process. Phase I: In-memory Python console application only - No databases, no files, no authentication - No web or API concepts - No external services.

### Quality Principles
Clean architecture. Clear separation of concerns. Proper error handling for invalid inputs and edge cases. Readable, simple, and well-structured code. Menu-driven CLI interface.

### Phase I Required Features
Basic Level Only: Add Task, View Task List, Update Task, Delete Task, Mark Task Complete / Incomplete.

## Scope Constraints
Each phase has a strict scope that must not be exceeded. No features from future phases may be implemented in earlier phases.

## Implementation Standards
All implementations must follow the technology constraints and quality principles specified. Code must be maintainable and follow clean architecture patterns.

## Governance
This constitution is the supreme governing document for all agents. All development must comply with these principles. Amendments require formal approval and documentation.

**Version**: 1.0.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2025-12-27
