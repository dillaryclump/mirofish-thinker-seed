"""
Test that MiroThinker seeds integrate with MiroFish's ontology pipeline.
"""

import pytest
import os
import tempfile
from backend.mirothinker_seed.researcher import MiroThinkerResearcher
from backend.mirothinker_seed.seed_builder import SeedBuilder


@pytest.mark.asyncio
async def test_seed_produces_valid_text_for_ontology(research_config):
    """Verify that the text seed output is suitable for MiroFish's
    ontology generator (non-empty, well-structured text)."""
    researcher = MiroThinkerResearcher(config=research_config)
    try:
        result = await researcher.research(
            topic="Test ontology injection",
            prediction_goal="Test prediction",
        )

        builder = SeedBuilder()
        text = builder.build_text_seed(result)

        # The text should be non-empty and contain structured sections
        assert len(text) > 50
        assert "# Research Report:" in text

        # Should be saveable as a file that MiroFish can read
        with tempfile.NamedTemporaryFile(
            mode="w", suffix=".txt", delete=False
        ) as f:
            f.write(text)
            temp_path = f.name

        try:
            assert os.path.getsize(temp_path) > 0
        finally:
            os.unlink(temp_path)
    finally:
        await researcher.close()
