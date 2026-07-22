<p align="center">
  <img src="assets/harness-axis-header.svg" alt="Harness Axis — Map it. Trace it. Prove it. Evolve it." width="100%">
</p>

<p align="center">
  <strong>The knowledge-system engineering suite.</strong><br>
  Score the harness you have. Understand what the evidence says. Improve it safely. Prove what changed.
</p>

<p align="center">
  <a href="https://youkistudios.github.io/harness-axis/"><strong>Explore the site →</strong></a>
  · <a href="docs/PRODUCT-THESIS.md">Product thesis</a>
  · <a href="docs/ARCHITECTURE.md">Architecture</a>
  · <a href="docs/ROADMAP.md">Roadmap</a>
</p>

<p align="center">
  <img alt="Status: specification pre-alpha" src="https://img.shields.io/badge/status-specification%20pre--alpha-7c5cff">
  <img alt="Evidence first" src="https://img.shields.io/badge/doctrine-evidence%20first-35d6ff">
  <img alt="Target behavior: read only" src="https://img.shields.io/badge/target-read%20only-63f5b5">
  <a href="LICENSE"><img alt="Apache 2.0" src="https://img.shields.io/badge/license-Apache--2.0-aeb9d6"></a>
</p>

> [!IMPORTANT]
> Harness Axis is currently a **public specification and repository foundation**. The architecture is ratified; the production engine is not yet released. Current documents describe intended behavior and acceptance gates, not unsupported implementation claims.

## ⚡ The problem

Modern AI and knowledge systems rarely live in one configuration file. Their behavior emerges from instructions, agents, tools, hooks, permissions, memory stores, generated projections, runtime state, and years of accumulated change.

A polished folder can still hide:

- competing sources of authority;
- capabilities that are declared but not alive;
- stale paths with active callers;
- generated copies mistaken for canonical truth;
- dependencies that make a “simple cleanup” dangerous;
- confident scores built on incomplete evidence.

**File presence is not architecture. Documentation is not mechanism. Activity is not health.**

## ✦ The solution

Harness Axis provides one evidence-backed lifecycle:

```text
Harness Score → Harness Atlas → Harness Forge → Harness Score
      baseline       understand       improve          verify
```

The visible journey is powered by three supporting engines:

```text
Harness Foundation → Harness Trace → Harness Wires
      standards          evidence        connections
```

Score comes first for the user. Internally, no score is calculated until Foundation, Trace, and Wires produce an admissible evidence package.

## 🧭 The six layers

| Layer | What it does | Why it matters |
|---|---|---|
| **📊 Harness Score** | Establishes the baseline, evaluates frozen evidence, exposes confidence, and verifies improvement. | You need an honest starting point before changing anything. |
| **🗺️ Harness Atlas** | Turns architecture, evidence, vitality, risk, and drift into navigable human views. | A score without explanation is a verdict, not understanding. |
| **🔥 Harness Forge** | Rehearses governed changes with approvals, rollback, and post-change verification. | Diagnosis only creates value when improvement can happen safely. |
| **🧱 Harness Foundation** | Defines schemas, standards, invariants, authority, and compatibility contracts. | Every assessment needs a stable and versioned frame of reference. |
| **🔎 Harness Trace** | Discovers artifacts, binds evidence, models vitality, compares history, and reports blind spots. | Claims should never outrun what the system actually observed. |
| **⚡ Harness Wires** | Resolves dependencies, lineage, data flow, coupling, and propagation paths. | The risk of change lives in connections, not isolated files. |

## 💎 The value

### For maintainers
Find authority conflicts, stale capabilities, hidden coupling, and risky migrations before they become incidents.

### For architects
Compare declared design with implemented mechanism, operational vitality, and admissible evidence.

### For assurance teams
Receive reproducible scores with visible coverage, limitations, rubric versions, and immutable evidence references.

### For organizations
Turn harness improvement into a measurable loop rather than periodic cleanup or intuition-led rewrites.

## 🔁 The operating doctrine

1. **Score the existing harness first.** Freeze scope and establish a baseline before mutation.
2. **Show the evidence.** Every material claim must resolve to observations and coverage limits.
3. **Separate dimensions.** Architecture, mechanism, vitality, and evidence strength are not interchangeable.
4. **Treat unknown as valid.** Missing evidence produces uncertainty—not invented confidence.
5. **Map blast radius.** Static references do not prove activation, but ignored dependencies still create risk.
6. **Forge behind gates.** Rehearsal, approval, rollback, and verification precede mutation.
7. **Rescore the result.** Improvement is only claimed when matched evidence supports it.

## 🧪 Current status

| Area | Status |
|---|---|
| Brand and product boundaries | ✅ Ratified |
| Public workflow | ✅ Ratified |
| Evidence-engine thesis | ✅ Complete |
| Product and architecture specification | ✅ Complete |
| Repository and public site foundation | ✅ Active |
| Production implementation | 🚧 Planned |
| Independent security review | ⏳ Required before engine alpha |
| Evidence-backed engine release | ⏳ Not yet released |

See the [roadmap](docs/ROADMAP.md) for binary release gates.

## 🛡️ Trust before theater

Harness Axis will not claim complete detection, runtime enforcement, safe automatic cleanup, or universal platform support without evidence. A bounded partial result is useful; a false complete result is a trust failure.

Read [THREAT-MODEL.md](THREAT-MODEL.md), [PROVENANCE.md](PROVENANCE.md), and [SECURITY.md](SECURITY.md).

## 🤝 Contributing

The most valuable early contributions are specification challenges, adversarial fixtures, schema review, accessibility feedback, and platform-profile requirements. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📜 License

Newly authored software and documentation in this repository are licensed under [Apache License 2.0](LICENSE), unless a file states otherwise. The repository contains no imported scanner code or Git history.
