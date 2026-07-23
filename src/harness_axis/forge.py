"""Baseline-bound planning only; no mutation implementation exists."""
from .core import forge_plan

MUTATION_SUPPORTED = False
__all__ = ["forge_plan", "MUTATION_SUPPORTED"]
