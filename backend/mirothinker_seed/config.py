"""
Configuration management for MiroThinker seed integration.
Reads from .env alongside MiroFish's existing config.
"""

import os
from dataclasses import dataclass


@dataclass
class MiroThinkerConfig:
    """All MiroThinker-specific configuration."""

    # API connection
    api_base: str = os.getenv(
        "MIROTHINKER_API_BASE", "http://localhost:1234/v1"
    )
    api_key: str = os.getenv("MIROTHINKER_API_KEY", "not-needed")
    model: str = os.getenv("MIROTHINKER_MODEL", "MiroThinker-1.7")

    # Research behavior
    max_tool_calls: int = int(
        os.getenv("MIROTHINKER_MAX_TOOL_CALLS", "100")
    )
    research_timeout: int = int(
        os.getenv("MIROTHINKER_TIMEOUT", "600")
    )

    # Seed output
    seed_output_dir: str = os.getenv(
        "MIROTHINKER_SEED_DIR", "data/seeds"
    )
    seed_format: str = os.getenv(
        "MIROTHINKER_SEED_FORMAT", "text"
    )  # "text" or "json"

    # Feature flags
    enabled: bool = os.getenv(
        "MIROTHINKER_ENABLED", "true"
    ).lower() == "true"
    fallback_to_manual: bool = os.getenv(
        "MIROTHINKER_FALLBACK", "true"
    ).lower() == "true"

    @classmethod
    def from_env(cls):
        return cls()
