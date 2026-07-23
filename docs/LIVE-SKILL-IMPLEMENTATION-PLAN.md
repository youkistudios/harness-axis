# Harness Axis — Live Skill Implementation Plan

**Status:** executed and dual-client witnessed as `0.1.0-alpha.2`
**Date:** 2026-07-23  
**Workspace:** `~/Desktop/AI HUB/` only  
**Primary repository:** `~/Desktop/AI HUB/harness-axis`  
**Mechanism incubator:** `~/Desktop/AI HUB/harness-observatory`

## 1. Corrected starting point

Harness Axis began this phase as a public specification shell. The executable alpha described by this plan is implemented and witnessed in Claude Code and Codex; later maturity gates remain recorded below.

The private `harness-observatory` incubator already contains:

- four project-local Agent Skills;
- approximately 5,500 lines across skills, tools, and tests;
- 36 passing unit tests;
- a passing integration proof covering scope, clean-before, clean-after, score, vitality, drift, impact, visualization, and comparative reporting;
- schemas for topology, capability evidence, vitality, drift, change impact, and change specifications;
- deterministic packaging and validation;
- working tools for topology census, frozen review runs, HARNESS-100 scoring, vitality, drift, static impact, and offline reports.

The real problem is **product fragmentation**:

1. Harness Observatory contains working mechanism but is private and provenance-blocked.
2. Harness Axis contains the public identity and architecture but no runtime.
3. The build plan treats implementation as greenfield and does not acknowledge the incubator's proven assets.
4. The public site duplicates `docs/` and `site/`, creating two sources of truth.

The program should consolidate proven mechanism into Harness Axis without importing bytes whose ownership or redistribution status is unresolved.

## 2. Product decision

Harness Axis should be one installable system with **three user-facing skills** and three internal evidence modules.

### User-facing skills

| Skill | User job | Release behavior |
|---|---|---|
| `harness-score` | Review a harness, establish a baseline, and rescore a matched run | Primary entry point; read-only |
| `harness-atlas` | Render or re-render a verified run into one offline report | Read-only projection |
| `harness-forge` | Produce impact-aware improvement and rehearsal plans | Plan-only in first alpha; no live mutation |

### Internal modules

| Module | Internal responsibility | Why it is not a separate ritual |
|---|---|---|
| Harness Foundation | Schemas, profiles, rubric versions, invariants | Loaded automatically by Score/Forge |
| Harness Trace | Scope, topology, bounded observation, snapshot, coverage | Executed automatically by Score |
| Harness Wires | Static dependencies, lineage, drift, impact, unknown boundaries | Consumed automatically by Score/Forge |

This preserves the six-part architecture without forcing users to invoke six overlapping skills. The skills remain thin workflow adapters over one tested CLI/library.

## 3. First useful release

The first executable alpha must do one complete job:

> Point Harness Score at a target and receive a truthful, read-only, source-bound report showing what was observed, what remains unknown, what appears stale or conflicted, what depends on what, and how defensible the assessment is.

### Target journey

```text
$harness-score TARGET
→ validate output is outside TARGET
→ census topology and classify zones
→ freeze a bounded source snapshot
→ inspect control/state surfaces without executing target content
→ author a bounded semantic assessment
→ derive static dependencies and explicit unknowns
→ calculate an evidence-capped HARNESS-100 baseline
→ render one offline Harness Atlas report
→ verify hashes and emit a receipt
```

### Required outputs

```text
HARNESS-RUN/
├── RUN.json
├── COVERAGE.json
├── TOPOLOGY.json
├── SOURCE-SNAPSHOT.json
├── OBSERVATIONS.jsonl
├── WIRES.json
├── ASSESSMENT.json
├── SCORE.json
├── HARNESS-AXIS.html
├── LIMITATIONS.md
└── MANIFEST.sha256
```

A stranger must be able to answer:

- What did it inspect?
- What did it not inspect?
- What controls and capabilities did it find?
- Which claims are structural, operational, or unknown?
- What authority conflicts or stale paths exist?
- What direct and transitive references matter?
- What score was produced, under which evidence mode and rubric?
- What should be investigated next?

## 4. Existing-asset disposition

Before implementation, classify every incubator component as one of:

- **ADOPT:** clearly project-owned and safe to move with attribution;
- **REIMPLEMENT:** behavior is useful but source redistribution is unresolved;
- **RETAIN INTERNAL:** useful evidence or fixture that cannot be public;
- **RETIRE:** duplicate or misleading surface.

### Initial classification

| Existing asset | Proposed disposition |
|---|---|
| HARNESS-100 rubric, scorer, snapshot contract | ADOPT after ownership receipt |
| Observatory run envelope and prepare/complete/verify flow | ADOPT and simplify |
| Topology census, vitality, drift, impact tools | ADOPT after source review |
| Visualizer renderer | ADOPT as Harness Atlas library, not a standalone product repo |
| `clean-my-ai-harness` imported scanner | REIMPLEMENT unless redistribution authority is documented |
| Private populated-vault evidence | RETAIN INTERNAL; derive synthetic fixtures only |
| Existing four project-local skills | Use as behavioral fixtures; replace with three public adapters |
| Observatory orchestration prose | RETIRE after executable CLI owns the journey |

No file enters Harness Axis merely because it already exists. The source ledger records origin, owner, hash, decision, and reviewer.

## 5. Repository shape

```text
harness-axis/
├── pyproject.toml
├── src/harness_axis/
│   ├── cli.py
│   ├── foundation/
│   ├── trace/
│   ├── wires/
│   ├── score/
│   ├── atlas/
│   ├── forge/
│   └── receipts/
├── skills/
│   ├── harness-score/SKILL.md
│   ├── harness-atlas/SKILL.md
│   └── harness-forge/SKILL.md
├── schemas/
├── fixtures/
│   ├── synthetic-small/
│   ├── authority-conflict/
│   ├── stale-live-caller/
│   ├── partial-coverage/
│   └── hostile-input/
├── examples/
│   └── synthetic-run/
├── tests/
├── docs/
└── scripts/
```

`docs/` becomes the only website source. `site/` is removed after a byte-for-byte preservation check.

## 6. Execution phases

## Phase A — Reality consolidation

1. Create `feature/live-skill-alpha` from public `main`.
2. Freeze the current public and incubator trees with manifests.
3. Build the component disposition/source ledger.
4. Resolve ownership of HARNESS-100 and each first-party incubator tool.
5. Record the imported cleaner as blocked unless authority is explicit.
6. Replace the roadmap's greenfield assumptions with this consolidation plan.
7. Remove the duplicate `site/` source only after confirming Pages uses `docs/`.

**Gate A:** every reused byte has a documented owner and disposition; no private evidence enters the public tree.

## Phase B — Smallest live vertical slice

1. Add a dependency-free Python package and `harness` CLI.
2. Implement safe target/output boundaries, symlink refusal, redaction, budgets, cancellation, atomic finalization, and run states.
3. Implement metadata-first topology and truthful coverage.
4. Implement a narrow original Trace detector set:
   - declared skills/agents/hooks/settings;
   - missing referenced paths;
   - duplicate authority candidates;
   - declared-but-empty capability stores;
   - stale paths with live textual callers;
   - generated/canonical ambiguity.
5. Emit plain JSON and Markdown first.
6. Add the `harness-score` Agent Skill as the primary adapter.

**Gate B:** the tool completes a read-only run against its own repository, catches the duplicated-site issue in the frozen pre-fix fixture, never mutates the target, and reports coverage/unknowns.

## Phase C — Score and Atlas integration

1. Bind the frozen snapshot to an evidence-capped HARNESS-100 assessment.
2. Preserve scoring independence: discovery cannot edit the rubric.
3. Move the tested visualizer behind the Atlas module.
4. Render one self-contained `HARNESS-AXIS.html` plus immutable sidecars.
5. Add `harness-atlas` for rendering or verifying an existing run.
6. Publish one synthetic sample run in the repository.

**Gate C:** a stranger can see a real example output before installing; every report claim links to a sidecar/evidence reference and partial coverage appears above the score.

## Phase D — Live private case study

Run the same release candidate against:

1. the Harness Axis repository;
2. the Harness Observatory incubator;
3. one selected HELIX/AXON/PyFusion target already covered by prior audits.

Compare the new result with existing audit findings. Record false positives, false negatives, runtime, bytes read, coverage, and target before/after hashes.

Do not publish private paths or vault content. Convert only generalized failure shapes into synthetic fixtures.

**Gate D:** the system reproduces at least three previously verified findings, reports disagreements honestly, and leaves every target unchanged.

## Phase E — Harness Forge plan-only alpha

1. Add typed change specifications.
2. Add direct/transitive static impact and unresolved inbound boundaries.
3. Generate sequenced interventions with invariants, tests, rollback, and approval IDs.
4. Add `harness-forge` in **plan-only** mode.
5. Explicitly reject `apply` in the first public alpha.

**Gate E:** no recommendation is presented as safe without impact evidence, unknown inbound status, rollback requirements, and baseline binding.

## Phase F — Installation and release proof

1. Install the three Agent Skills project-locally and in isolated Claude Code/Codex homes.
2. Run live skill journeys in both supported clients.
3. Run unit, integration, hostile-input, cancellation, deterministic-output, and clean-install tests.
4. Build reproducible source/wheel/skill archives and checksums.
5. Activate CI when GitHub workflow authorization is available.
6. Replace the specification-only sample on the website with the witnessed real synthetic report.
7. Release `v0.1.0-alpha.1` only after the executable path is public.

**Gate F:** clean clone → install → `$harness-score fixture` → verified report works without builder intervention.

## 7. Test strategy

The initial suite must include:

- output-inside-target rejection;
- target before/after hash equality;
- symlink and path traversal containment;
- secret-bearing path/value redaction;
- malformed and oversized input bounds;
- deterministic repeated fixture output;
- truthful `COMPLETE`, `PARTIAL`, `FAILED`, and `CANCELLED` receipts;
- unknown remains unknown;
- file presence does not become activation;
- static reference does not become runtime evidence;
- score withheld or capped under insufficient evidence;
- report injection escaping and no remote assets;
- matched-mode requirement for score deltas;
- unchanged baseline requirement for impact/Forge;
- reproducible package and skill archives.

The existing 36 incubator tests become requirements input. They are not silently counted as Harness Axis tests until their implementation and provenance are accepted in the new repository.

## 8. Scope controls

### In the first executable alpha

- Claude Code and Codex Agent Skill adapters;
- Python 3.10+ CLI;
- read-only local targets;
- generic filesystem and structured-text observation;
- static dependency evidence;
- evidence-capped scoring;
- one offline report;
- Forge plan-only output.

### Explicitly deferred

- automatic cleanup;
- mutation of a live target;
- hosted service;
- runtime monitoring;
- universal platform profiles;
- leaderboards;
- 100k proof as a blocker for the first useful development release;
- independent enterprise reviews as a blocker for local alpha use.

Scale, external security review, and stranger testing remain required before a broad stable claim, not before the first honest executable alpha.

## 9. Definition of done

Harness Axis stops being a specification-only repository when:

1. it contains installable Agent Skills and a tested CLI;
2. `$harness-score` runs against a real target without mutation;
3. the repository includes a visible example report;
4. a run exposes coverage, unknowns, evidence mode, score gates, and verification hashes;
5. Foundation, Trace, and Wires exist as executable modules rather than only names;
6. Atlas renders verified evidence rather than marketing diagrams;
7. Forge produces a baseline-bound plan but cannot mutate in alpha;
8. at least one installed client passes all three live skill journeys for alpha, every unwitnessed adapter is labeled, and both Claude Code and Codex pass before the dual-client claim graduates;
9. private audit evidence remains private;
10. the README leads with what runs now, not what may exist later.

## 10. Frozen alpha command and skill contract

### CLI

```bash
harness review TARGET --output RUN_DIR [--max-files N] [--max-bytes N]
harness atlas RUN_DIR --target TARGET --output HARNESS-AXIS.html
harness forge-plan RUN_DIR --target TARGET --change CHANGE.json --output PLAN_DIR
harness verify RUN_DIR
```

- `review` is read-only over `TARGET`, rejects output inside the target, and returns non-zero on `FAILED`; bounded runs return success only with `status: PARTIAL` visible in `RUN.json` and the report.
- `atlas` consumes an existing run, requires the matching original target identity, and writes outside both target and run; it cannot rescan or alter evidence.
- `forge-plan` requires a verified baseline, matching target identity, and output outside both target and run and emits impact, intervention, rollback, tests, unknown inbound boundaries, and an itemized approval manifest. It rejects every apply/mutate request in alpha.
- `verify` checks exact run inventory, hashes, required artifacts, and the stored target identity token without rereading target content. Atlas and Forge require the original target path and match it to that token before writing.

### Agent Skills

- `harness-score` invokes `review`, performs the bounded semantic judgment described by its contract, completes the evidence-capped score, invokes Atlas, and verifies the run.
- `harness-atlas` renders or explains an already-frozen run; it never upgrades evidence.
- `harness-forge` authors a change specification, invokes `forge-plan`, and stops at numbered human approval. Alpha contains no apply path.

The installer supports project-local placement plus isolated Claude Code (`~/.claude/skills`) and Codex (`~/.agents/skills`) roots. Each skill's `SKILL.md` points to the same package commands; no business logic is duplicated into adapters.

### Reuse boundary

Only files introduced or materially evolved by Youki Studios commits `0c759aff0e68e9d630177294e46314ff8e2e332d` and `445ab69c79cd4804d014d2341d74ded3fc5083f4`, plus the explicitly project-owned HARNESS-100 draft, are eligible for adoption with receipts. The byte-preserving `clean-my-ai-harness` import remains excluded; the vertical-slice scanner is newly authored in Harness Axis.

### Exact release witness

From a clean checkout and isolated roots:

```bash
./tests/run.sh
HARNESS_AXIS_PREFIX=/tmp/harness-prefix \
CLAUDE_CONFIG_DIR=/tmp/harness-claude \
AGENTS_CONFIG_DIR=/tmp/harness-codex ./install.sh
/tmp/harness-prefix/bin/harness review fixtures/synthetic-small --output /tmp/harness-axis-run
/tmp/harness-prefix/bin/harness atlas /tmp/harness-axis-run --target fixtures/synthetic-small --output /tmp/HARNESS-AXIS.html
/tmp/harness-prefix/bin/harness verify /tmp/harness-axis-run
python3 scripts/build_dist.py --check
```

Success requires `RUN.json`, coverage/topology/observations/wires/score sidecars, one offline HTML report, and a verifying `MANIFEST.sha256`; target hashes before and after must match.

## 11. Immediate build order

```text
source ledger
→ package and safety kernel
→ narrow Trace detectors
→ run envelope and coverage
→ harness-score skill
→ HARNESS-100 binding
→ Atlas report + sample
→ private case-study validation
→ Forge plan-only skill
→ dual-client install witnesses
→ public alpha
```

The first public proof should be intentionally concrete:

> Harness Axis reviewed its own pre-fix repository, detected the duplicate website authority and other bounded findings, stated exactly what it could not know, generated a verified report, and changed nothing.

That is more valuable than another layer of doctrine.
