"""
Track token usage and estimated costs per MiroThinker research run.
"""

import logging
from dataclasses import dataclass

logger = logging.getLogger(__name__)


@dataclass
class CostEstimate:
    """Track token usage and estimated costs per research run."""
    input_tokens: int = 0
    output_tokens: int = 0
    tool_calls: int = 0

    # Rough cost per 1M tokens (adjust for your provider)
    input_cost_per_m: float = 0.50
    output_cost_per_m: float = 1.50

    @property
    def estimated_cost_usd(self) -> float:
        return (
            (self.input_tokens / 1_000_000)
            * self.input_cost_per_m
            + (self.output_tokens / 1_000_000)
            * self.output_cost_per_m
        )

    def log_summary(self, topic: str):
        logger.info(
            f"Cost estimate for '{topic}': "
            f"${self.estimated_cost_usd:.4f} "
            f"({self.input_tokens} in, "
            f"{self.output_tokens} out, "
            f"{self.tool_calls} tool calls)"
        )
