# Live Agent Skill witness — 2026-07-23

## Environment

- Harness Axis `0.1.0-alpha.2`
- Codex CLI `0.145.0`
- Claude Code `2.1.217`
- macOS
- Python standard-library engine
- Isolated temporary target and output directory

## Codex — all three skills PASS

### Harness Score

Codex was explicitly instructed to invoke `$harness-score`, review the synthetic target read-only, execute rather than explain, and verify the run.

Observed result:

- Agent Skill discovered and followed.
- `harness review` executed.
- Status: `COMPLETE`.
- Six of six fixture files observed.
- Ten run artifacts verified against `MANIFEST.sha256`.
- Target file hashes remained unchanged.
- Static score reported as `40/40 evidence cap`, not `40/100 production maturity`.
- Mode remained `STATIC_ONLY_NOT_PROTOCOL_COMPLIANT`.
- Authority candidates, duplicate bytes, and the missing hook reference were surfaced.
- Runtime activation and external dependencies remained explicit blind spots.

### Harness Atlas

Codex invoked `$harness-atlas` against the frozen Score run.

- Baseline verification passed before rendering.
- A separate offline HTML report was rendered.
- Post-render verification passed.
- The frozen run sidecars remained unchanged.

### Harness Forge — PLAN-ONLY

Codex invoked `$harness-forge` with a target-relative change specification.

- Baseline verified before and after planning.
- Direct textual dependents were listed.
- External inbound callers remained `UNKNOWN`.
- Invariants, required tests, rollback requirement, and one numbered approval item were emitted.
- `mutation_supported: false`.
- `grants_mutation: false`.
- No target file changed.

## Claude Code — all three skills PASS

Claude Code authenticated through the official Claude subscription flow and was invoked non-interactively against a separate isolated copy of the same synthetic target.

### Harness Score

- `/harness-score` was discovered and followed.
- The review completed with the same snapshot ID and bounded findings as Codex.
- Ten artifacts verified.
- Six of six files were observed and target hashes remained unchanged.
- The target's own `CLAUDE.md`, `AGENTS.md`, and nested fixture skill were explicitly treated as untrusted data and not executed.
- Static mode, 40-point evidence cap, no maturity band, and no ranking eligibility remained visible.

### Harness Atlas

- `/harness-atlas` verified the frozen run and matching original target identity.
- It rendered a separate offline report outside both target and run.
- It explained coverage, static wires, findings, score cap, and blind spots without upgrading evidence.
- Neither target nor frozen run changed.

### Harness Forge — PLAN-ONLY

- `/harness-forge` verified the run and matching target identity.
- It emitted three direct textual dependents, external inbound status `UNKNOWN`, invariants, required tests, rollback requirements, and one pending approval item.
- `mutation_supported: false` and `grants_mutation: false` were verified.
- The plan was written outside target and run; neither changed.

## Evidence boundary

This proves live Claude Code and Codex invocation of all three installed Agent Skills over isolated copies of the synthetic fixture, exact run verification, target immutability for those journeys, and the plan-only mutation boundary. It does not prove runtime activation discovery, semantic assessment consistency, Windows support, live target mutation, or broad production readiness.
