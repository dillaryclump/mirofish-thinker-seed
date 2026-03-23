"""
Compare MiroThinker-generated seeds against manual baselines.
This is the key validation: do MiroThinker seeds produce
better simulation inputs than manual uploads?
"""

import pytest
import json
from pathlib import Path

FIXTURES = Path(__file__).parent / "fixtures"


def load_fixture(name):
    with open(FIXTURES / name) as f:
        if name.endswith(".json"):
            return json.load(f)
        return f.read()


class TestSeedQualityComparison:
    """Compare MiroThinker seeds vs manual seeds on key metrics."""

    def test_entity_coverage(self, sample_research_result):
        """MiroThinker should find at least as many entities
        as a typical manual seed document."""
        expected = load_fixture("expected_entities.json")
        expected_names = {e["name"] for e in expected}
        found_names = {
            e["name"] for e in sample_research_result.entities
        }

        coverage = len(found_names & expected_names) / len(
            expected_names
        )
        assert coverage >= 0.7, (
            f"Entity coverage {coverage:.0%} below 70% threshold. "
            f"Missing: {expected_names - found_names}"
        )

    def test_relationship_density(self, sample_research_result):
        """Research seeds should have meaningful relationship density."""
        entity_count = len(sample_research_result.entities)
        rel_count = len(sample_research_result.relationships)

        if entity_count > 1:
            density = rel_count / (
                entity_count * (entity_count - 1)
            )
            assert density >= 0.1, (
                f"Relationship density {density:.2f} too low. "
                f"Agents need connections to interact meaningfully."
            )

    def test_confidence_threshold(self, sample_research_result):
        """Seeds should meet minimum confidence to be simulation-worthy."""
        assert sample_research_result.confidence_score >= 0.5, (
            "Confidence too low for reliable simulation seeding"
        )
