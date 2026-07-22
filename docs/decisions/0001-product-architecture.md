# ADR-0001: Harness Axis product architecture

- **Status:** Accepted
- **Date:** 2026-07-22

## Context

The earlier product language mixed an umbrella observability concept, a numbered scoring tool, and an independently branded evidence engine. It did not clearly distinguish the public journey from internal computation dependencies.

## Decision

Adopt Harness Axis as the parent brand with six modules:

- public product plane: Harness Score, Harness Atlas, Harness Forge;
- supporting evidence plane: Harness Foundation, Harness Trace, Harness Wires.

The public journey is `Score → Understand → Improve → Rescore`. Starting Score internally invokes Foundation, Trace, and Wires before evaluation.

## Consequences

- Existing harnesses are baselined before change.
- Score remains the user entry point without allowing evidence-free scoring.
- Each layer has one governing question and prohibited authority.
- Forward-facing documentation uses one coherent naming grammar.
