# Provenance

Harness Axis is a newly authored project derived from behavioral requirements and architecture research. This repository was initialized with a new Git history and does not contain the imported scanner source or its Git history.

## Publication posture

The project does **not** currently claim formal clean-room implementation. Some specification authors reviewed historical tools while developing broader requirements. The public claim is narrower: repository contents are newly authored for Harness Axis, and imported source bytes were excluded.

## Component ledger

The public component ledger is maintained at [`provenance/COMPONENTS.json`](provenance/COMPONENTS.json). The executable alpha's source-disposition receipt is [`provenance/IMPLEMENTATION-SOURCES.json`](provenance/IMPLEMENTATION-SOURCES.json). It records the newly authored engine and skills, the local Observatory incubator's requirements-only role, and the explicit exclusion of the publication-blocked cleaner import. Every implementation component must record:

- path ownership;
- authorship;
- requirements sources;
- source-exposure notes;
- third-party dependencies;
- imported-byte and imported-history declarations;
- license authority;
- reviewer.

## Historical material boundary

Historical combined repositories, imported branches, private vault evidence, and client material are outside this repository. They must not be copied into fixtures, examples, screenshots, issue bodies, test snapshots, or release artifacts.

## Verification

The dependency-free local validator checks both ledgers, executable/skill surfaces, required public files, local documentation links, and product/status language. Reviewed GitHub Actions definitions are staged under `automation/workflows/`; they move to `.github/workflows/` after the repository OAuth credential receives GitHub’s required `workflow` scope. Until then, do not describe CI as active. Future release gates add source-similarity review, dependency inventory, secret scanning, and independently witnessed artifact reproduction.

## Reporting a concern

Open a provenance issue without including restricted content, or use the private channel described in [SECURITY.md](SECURITY.md) when disclosure itself could expose third-party material.
