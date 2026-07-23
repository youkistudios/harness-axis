---
name: harness-forge
description: Create a baseline-bound, impact-aware improvement plan from a verified Harness Axis run. Use when asked how to improve, relocate, consolidate, retire, or change a reviewed harness safely.
license: Apache-2.0
compatibility: Python 3.10+ and the Harness Axis package.
---
# Harness Forge — plan-only alpha

Forge plans against evidence. It does not mutate in this alpha.

1. Require a verified Harness Axis run; run `harness verify RUN_DIR`.
2. Author a small change JSON with `summary` and safe target-relative `paths`. Do not include secrets or absolute private paths.
3. Run `harness forge-plan RUN_DIR --target TARGET --change CHANGE.json --output PLAN_DIR`. The target identity must match the frozen run; output must be outside both target and run.
4. Read `IMPACT.json`, `PLAN.json`, and `APPROVALS.json`. Name direct dependents, unknown external inbound callers, invariants, required tests, rollback requirements, and numbered pending items.
5. Stop at human review. `grants_mutation` is false and `mutation_supported` is false. Never imply that approval applies changes.

A plan is not proof of safety. No apply, cleanup, move, delete, or rewrite path exists in the alpha.
