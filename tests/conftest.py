import pytest
import asyncio
import json
import subprocess
import time
import httpx


@pytest.fixture(scope="session")
def event_loop():
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session")
def mock_mirothinker_server():
    """Start mock MiroThinker server for the test session."""
    proc = subprocess.Popen(
        ["python", "tests/mocks/mock_mirothinker.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    time.sleep(2)  # Wait for server startup
    yield "http://localhost:1234/v1"
    proc.terminate()
    proc.wait()


@pytest.fixture
def research_config(mock_mirothinker_server):
    from backend.mirothinker_seed.researcher import ResearchConfig
    return ResearchConfig(
        api_base=mock_mirothinker_server,
        model="mock-mirothinker",
        max_tool_calls=10,
        timeout=30,
    )


@pytest.fixture
def sample_research_result():
    from backend.mirothinker_seed.researcher import ResearchResult
    return ResearchResult(
        topic="Fed rate decision",
        raw_findings="The Federal Reserve is considering...",
        entities=[
            {
                "name": "Federal Reserve",
                "type": "Organization",
                "description": "US central bank",
                "stance": "Data-dependent",
                "influence_level": "high",
            }
        ],
        relationships=[
            {
                "source": "Jerome Powell",
                "target": "Federal Reserve",
                "type": "LEADS",
                "description": "Chair",
            }
        ],
        key_facts=[
            {"claim": "Inflation above 2%", "confidence": "high"}
        ],
        confidence_score=0.85,
    )
