"""
End-to-end seed generation pipeline test.
Requires mock MiroThinker server running.
"""

import pytest
import os
import tempfile
from backend.mirothinker_seed.researcher import MiroThinkerResearcher
from backend.mirothinker_seed.seed_builder import SeedBuilder


@pytest.mark.asyncio
async def test_full_seed_pipeline(research_config):
    """Test the complete flow: research → seed document."""
    researcher = MiroThinkerResearcher(config=research_config)
    try:
        result = await researcher.research(
            topic="Federal Reserve rate decision March 2026",
            prediction_goal="How will markets react to a 25bp cut?",
            context="Focus on US equity markets",
        )

        assert len(result.entities) > 0
        assert result.confidence_score > 0

        with tempfile.TemporaryDirectory() as tmpdir:
            builder = SeedBuilder(output_dir=tmpdir)

            # Test JSON seed
            json_result = builder.build_seed_document(result)
            assert os.path.exists(json_result["file_path"])
            assert json_result["metadata"]["source"] == "mirothinker"

            # Test text seed
            text = builder.build_text_seed(result)
            assert "# Research Report:" in text
            assert len(text) > 100
    finally:
        await researcher.close()
