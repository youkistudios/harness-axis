# Harness Axis Roadmap

Harness Axis uses evidence gates rather than percentage-complete theater.

## v0.1.0-alpha.1 — executable vertical slice

**Implemented locally on `feature/live-skill-alpha`:**

- [x] Three user-facing Agent Skills: Score, Atlas, Forge.
- [x] Foundation, Trace, Wires, Score, Atlas, and Forge package modules.
- [x] Dependency-free CLI and isolated installer.
- [x] Read-only bounded review with output-outside-target enforcement.
- [x] Coverage, topology, snapshot, observations, static wires, findings, and immutable run manifest.
- [x] Static evidence-capped score with no maturity/ranking claim.
- [x] Self-contained offline Atlas report.
- [x] Baseline-bound Forge impact plan with mutation unavailable.
- [x] Synthetic run and plan committed as visible examples.
- [x] Unit, clean-install, target-immutability, verification, and deterministic archive tests.
- [x] One canonical `docs/` website source; duplicate `site/` removed.
- [x] Live Score, Atlas, and Forge Agent Skill journeys in Codex.
- [ ] Live Agent Skill journeys in Claude Code (blocked by local authentication, not counted as passed).
- [ ] Public prerelease and website witness.

**Alpha release gate:** clean clone → install → review fixture → Atlas → Forge plan → verify passes mechanically, with at least one witnessed client and every unwitnessed adapter labeled. Both clients remain required before the broader dual-client support claim graduates from alpha.

## v0.1.x — precision and adversarial hardening

- [ ] Expand malformed, oversized, deep-tree, permission, symlink, report-injection, and cancellation fixtures.
- [ ] Reduce static path-reference false positives with typed parsers.
- [ ] Add explicit control-plane denominators and priority scanning.
- [ ] Add schema validation without a runtime dependency.
- [ ] Add matched before/after comparison.
- [ ] Publish detector limitations and false-positive challenge fixtures.

**Exit:** bounded hostile inputs cannot produce a false `COMPLETE`, leak a private path, or mutate a target.

## v0.2 — semantic evidence binding

- [ ] Add a bounded Agent Skill semantic-review contract over the frozen mechanical run.
- [ ] Bind every score rationale to snapshot-relative evidence.
- [ ] Preserve discovery/scoring independence and rubric hashes.
- [ ] Add capability states separating declared, wired, populated, observed, successful, healthy, degraded, stale, and unknown.
- [ ] Compare results against prior HELIX/AXON/PyFusion audits without publishing private evidence.

**Exit:** repeated reviewers can challenge each score claim from the same frozen sidecars.

## v0.3 — Forge rehearsal, still no live mutation

- [ ] Typed dependency edges beyond textual references.
- [ ] Direct/transitive impact with approved inbound roots.
- [ ] Disposable-target rename/relocation rehearsal.
- [ ] Invariants, deterministic acceptance tests, rollback completeness, and matched rescore.
- [ ] Kill-point and partial-write tests in disposable fixtures.

**Exit:** a rehearsal can fail safely and prove rollback on a fixture. This does not authorize live apply.

## Before stable or mutation support

- independent security and accessibility review;
- clean-machine reproduction outside the builder environment;
- broader macOS/Linux compatibility receipts;
- named scale claims on named hardware;
- explicit separate decision for any live mutation command.

## Not planned for the current alpha

Automatic cleanup, target code execution, runtime monitoring, hosted accounts, leaderboards, universal platform support, or claims that static review proves operational health.
