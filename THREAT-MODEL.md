# Threat Model

## Protected assets

- target filesystem integrity;
- private paths, content, credentials, and client identity;
- evidence and report integrity;
- score independence;
- release provenance;
- user trust in completeness claims.

## Trust boundaries

```text
user request
→ installed Harness Axis
→ untrusted target filesystem
→ private local evidence
→ shareable Atlas report
→ public release artifact
```

## Primary threats

| Threat | Required control |
|---|---|
| Target content attempts instruction or code injection | Treat all target content as inert data; never execute target scripts, hooks, links, tests, installers, or macros |
| Symlink or path escape | Canonical path checks, no symlink following, output outside target |
| Oversized or malformed input | Per-parser depth, size, item, memory, and time limits |
| False complete result | Coverage denominators, explicit budgets, mandatory `PARTIAL` state on required-zone truncation |
| Secret or private-path leak | Deterministic redaction, shareability classes, canary tests |
| Score gaming | Frozen evidence boundary and independent versioned scoring standard |
| Atlas invents hidden claims | Atlas consumes frozen sidecars and performs no discovery or score mutation |
| Forge mutates unsafely | Baseline, impact analysis, rehearsal, explicit approval, rollback, and post-change verification |
| Evidence tampering | Canonical serialization, hashes, atomic finalization, verification command |
| Supply-chain compromise | Minimal dependencies, lock/checksum policy, dependency review, signed or checksummed releases |

## Security doctrine

A materially false completeness claim is a security and trust incident. Unknown, partial, and unsupported are valid outcomes. Convenience never justifies silently upgrading them to certainty.

## Current boundary

This repository now contains an executable read-only alpha. Target/output separation, non-followed symlinks, bounded reads, target before/after snapshot equality, static evidence caps, escaped offline reports, baseline-bound Forge plans, and manifest verification are exercised by the local suite. Runtime activation evidence, hostile-input breadth, live mutation, and broad production readiness remain unproven and unclaimed.
