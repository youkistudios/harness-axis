# Harness Axis Architecture

## Product plane and evidence plane

Harness Axis uses two coordinated planes so the public workflow remains simple without compromising technical truth.

```text
PRODUCT PLANE
Harness Score → Harness Atlas → Harness Forge → Harness Score

EVIDENCE PLANE
Harness Foundation → Harness Trace → Harness Wires
```

## 📊 Harness Score

**Question:** How strong and trustworthy is the current harness?

Score owns baseline assessment, rubric evaluation, confidence, hard gates, and matched rescore. It consumes frozen evidence and cannot change that evidence to improve a result.

## 🗺️ Harness Atlas

**Question:** How can a human understand the result?

Atlas renders architecture, authority, vitality, evidence, dependency, drift, and risk views. Every visual claim links back to frozen data. Atlas is a projection—not a second source of truth.

## 🔥 Harness Forge

**Question:** How can the harness be safely improved?

Forge owns plans, rehearsal, approval manifests, rollback completeness, controlled application, and post-change verification. Mutation remains disabled until independent safety gates pass.

## 🧱 Harness Foundation

**Question:** What defines the system and its assessment rules?

Foundation versions schemas, invariants, authority rules, compatibility contracts, profile definitions, and the Harness Score Standard.

## 🔎 Harness Trace

**Question:** What exists, and what evidence supports it?

Trace scopes the target, plans zones, performs bounded reads, emits observations, derives conservative vitality, compares matched history, and freezes the evidence package. It remains read-only.

## ⚡ Harness Wires

**Question:** How is everything connected?

Wires models direct and transitive dependencies, lineage, generated projections, path coupling, state relationships, and change propagation. It distinguishes static references from observed activation.

## Scoring transaction

```text
score request
→ freeze target and profile
→ load Foundation contracts
→ Trace topology and observations
→ Wires relationship graph
→ freeze evidence package
→ evaluate Harness Score Standard
→ render Harness Atlas
→ verify hashes and compatibility
```

## Change transaction

```text
verified baseline
→ author change specification
→ Wires impact analysis
→ Forge rehearsal on disposable target
→ approval + rollback gate
→ controlled application
→ Trace again
→ matched Harness Score
→ Atlas before/after explanation
```

## Independence boundaries

| Producer | Consumer | Immutable boundary |
|---|---|---|
| Foundation | Trace/Wires/Score | Versioned schemas and standards |
| Trace | Wires/Score/Atlas | Frozen observations and coverage |
| Wires | Score/Atlas/Forge | Typed relationships and unknown boundaries |
| Score | Atlas/Forge | Rubric version, result, confidence, gates |
| Forge | Trace | Declared change receipt; never hidden mutation |

These boundaries prevent discovery from gaming scores, visualization from inventing truth, and remediation from marking its own work successful.
