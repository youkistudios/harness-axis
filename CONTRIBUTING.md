# Contributing to Harness Axis

Harness Axis is an executable read-only alpha. Early contributions should make its detectors, evidence boundaries, skills, reports, and claims more precise, testable, accessible, or difficult to game.

## Valuable contributions now

- challenge a product law with a concrete counterexample;
- propose adversarial synthetic fixtures;
- review schema invariants and unknown states;
- document a harness/platform profile without private data;
- improve site or report accessibility;
- identify a misleading or unsupported claim;
- strengthen provenance and threat controls.

## Workflow

1. Open an issue describing the problem and acceptance evidence.
2. Fork the repository and create a focused branch.
3. Keep examples synthetic and free of secrets or client identifiers.
4. Run `./tests/run.sh`.
5. Submit a pull request explaining the claim changed and how it was verified.

## Required discipline

- Do not copy code, prose, tests, fixtures, or history from excluded historical branches.
- Do not add dependencies without purpose, license, and removal-path documentation.
- Do not describe planned behavior as implemented behavior.
- Do not weaken `PARTIAL` or `UNKNOWN` semantics for a cleaner demo.
- Do not combine evidence generation and score selection in one authority.

## Commit and review guidance

Use concise imperative commit subjects. Significant architecture changes require a decision record under `docs/decisions/`. Security and provenance changes require an owner review.

By contributing, you agree that your contribution is licensed under Apache License 2.0 and that you have the right to submit it.
