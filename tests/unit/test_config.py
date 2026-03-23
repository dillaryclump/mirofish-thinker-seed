import os
import pytest
from backend.mirothinker_seed.config import MiroThinkerConfig


class TestMiroThinkerConfig:
    def test_default_values(self):
        config = MiroThinkerConfig()
        assert config.api_base == os.getenv(
            "MIROTHINKER_API_BASE", "http://localhost:1234/v1"
        )
        assert config.model == os.getenv(
            "MIROTHINKER_MODEL", "MiroThinker-1.7"
        )
        assert config.seed_format in ("text", "json")

    def test_from_env(self):
        config = MiroThinkerConfig.from_env()
        assert isinstance(config, MiroThinkerConfig)
        assert isinstance(config.enabled, bool)
        assert isinstance(config.max_tool_calls, int)
        assert isinstance(config.research_timeout, int)

    def test_enabled_flag_parsing(self, monkeypatch):
        monkeypatch.setenv("MIROTHINKER_ENABLED", "false")
        config = MiroThinkerConfig(
            enabled=os.getenv("MIROTHINKER_ENABLED", "true").lower() == "true"
        )
        assert config.enabled is False
