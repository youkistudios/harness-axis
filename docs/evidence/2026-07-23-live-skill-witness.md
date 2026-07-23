# Live Agent Skill witness — 2026-07-23

## Environment

- Harness Axis `0.1.0-alpha.1`
- Codex CLI `0.145.0`
- macOS
- Python standard-library engine
- Isolated temporary target and output directory

## Harness Score — PASS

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

## Harness Atlas — PASS

Codex invoked `$harness-atlas` against the frozen Score run.

- Baseline verification passed before rendering.
- A separate offline HTML report was rendered.
- Post-render verification passed.
- The frozen run sidecars remained unchanged.

## Harness Forge — PASS, PLAN-ONLY

Codex invoked `$harness-forge` with a target-relative change specification.

- Baseline verified before and after planning.
- Direct textual dependents were listed.
- External inbound callers remained `UNKNOWN`.
- Invariants, required tests, rollback requirement, and one numbered approval item were emitted.
- `mutation_supported: false`.
- `grants_mutation: false`.
- No target file changed.

## Claude Code — BLOCKED BY LOCAL AUTH

The three skills are installed under `~/.claude/skills/`, but `claude auth status` reports `loggedIn: false`. No Claude live pass is claimed. The deterministic isolated installer test covers the Claude skill tree structurally; a real invocation remains pending successful local authentication.

## Evidence boundary

This proves live Codex invocation of all three Agent Skills over the synthetic fixture and the plan-only mutation boundary. It does not prove runtime activation discovery, semantic assessment consistency, Windows support, live target mutation, or broad production readiness.
