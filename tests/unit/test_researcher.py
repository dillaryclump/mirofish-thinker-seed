import pytest
from backend.mirothinker_seed.researcher import (
    MiroThinkerResearcher,
    ResearchResult,
)


@pytest.mark.asyncio
async def test_research_returns_structured_result(research_config):
    researcher = MiroThinkerResearcher(config=research_config)
    try:
        result = await researcher.research(
            topic="Federal Reserve rate decision",
            prediction_goal="Market reaction to rate cut",
        )
        assert isinstance(result, ResearchResult)
        assert len(result.entities) > 0
        assert result.confidence_score > 0
        assert result.topic == "Federal Reserve rate decision"
    finally:
        await researcher.close()


@pytest.mark.asyncio
async def test_research_handles_timeout(research_config):
    research_config.timeout = 1  # Force timeout
    research_config.api_base = "http://10.255.255.1:1234/v1"
    researcher = MiroThinkerResearcher(config=research_config)
    try:
        with pytest.raises(Exception):
            await researcher.research(
                topic="Test",
                prediction_goal="Test",
            )
    finally:
        await researcher.close()
