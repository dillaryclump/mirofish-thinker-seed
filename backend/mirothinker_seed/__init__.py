"""
MiroThinker Deep Seed Module
Replaces manual document upload with MiroThinker-powered research
for higher-fidelity seed material in MiroFish simulations.
"""

from .researcher import MiroThinkerResearcher
from .seed_builder import SeedBuilder

__all__ = ["MiroThinkerResearcher", "SeedBuilder"]
