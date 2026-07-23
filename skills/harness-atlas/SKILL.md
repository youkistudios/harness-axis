---
name: harness-atlas
description: Render, verify, or explain an existing frozen Harness Axis run without rescanning or upgrading its evidence. Use when asked to visualize, map, present, or inspect Harness Axis results.
license: Apache-2.0
compatibility: Python 3.10+ and the Harness Axis package.
---
# Harness Atlas

Atlas is a projection, never a second source of truth.

1. Require an existing Harness Axis run directory.
2. Run `harness verify RUN_DIR`; stop if any sidecar hash differs.
3. Supply the original reviewed target and run `harness atlas RUN_DIR --target TARGET --output OUTPUT.html`. The target identity must match the frozen run; output must be outside both target and run. Never alter either.
4. Explain orientation, coverage, score mode/cap, findings, dependencies, and limits from the verified artifacts.
5. Never infer activation, success, or authority from a visual node. Never hide `PARTIAL` status above a score.

Atlas does not scan, score, plan changes, or mutate targets.
