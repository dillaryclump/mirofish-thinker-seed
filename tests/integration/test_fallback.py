"""
Test graceful degradation when MiroThinker is unavailable.
"""

import pytest
from backend.mirothinker_seed.researcher import (
    MiroThinkerResearcher,
    ResearchConfig,
)
from backend.mirothinker_seed.config import MiroThinkerConfig


@pytest.mark.asyncio
async def test_fallback_on_connection_error():
    """When MiroThinker is unreachable, research should raise
    so the caller can fall back to manual upload."""
    config = ResearchConfig(
        api_base="http://localhost:19999/v1",  # Nothing here
        timeout=2,
    )
    researcher = MiroThinkerResearcher(config=config)
    try:
        with pytest.raises(Exception):
            await researcher.research(
                topic="Test fallback",
                prediction_goal="Test",
            )
    finally:
        await researcher.close()


def test_config_fallback_flag():
    """Verify fallback_to_manual flag is respected."""
    config = MiroThinkerConfig()
    assert config.fallback_to_manual is True
