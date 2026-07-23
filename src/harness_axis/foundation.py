"""Versioned contracts and invariants for Harness Axis."""
from .core import SCHEMA, canonical, digest

STATIC_STANDARD = "HARNESS-100-STATIC-ALPHA"
EVIDENCE_CAP = 40
RUN_STATES = ("COMPLETE", "PARTIAL", "FAILED", "CANCELLED")
