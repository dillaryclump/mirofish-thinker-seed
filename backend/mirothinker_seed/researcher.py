"""
MiroThinker research agent wrapper.
Performs deep multi-step research on a topic and returns
structured findings suitable for MiroFish's ontology pipeline.
"""

import os
import json
import logging
import time
import httpx
from typing import Optional
from dataclasses import dataclass, field

logger = logging.getLogger(__name__)


@dataclass
class ResearchConfig:
    """Configuration for MiroThinker research runs."""
    # MiroThinker API endpoint (sglang server or compatible)
    api_base: str = os.getenv(
        "MIROTHINKER_API_BASE", "http://localhost:1234/v1"
    )
    api_key: str = os.getenv("MIROTHINKER_API_KEY", "not-needed")
    model: str = os.getenv("MIROTHINKER_MODEL", "MiroThinker-1.7")

    # Research parameters
    max_tool_calls: int = 100        # cap per research run (full is 300)
    max_tokens: int = 16384
    temperature: float = 1.0
    top_p: float = 0.95
    repetition_penalty: float = 1.05

    # Timeout for long research runs (seconds)
    timeout: int = 600


@dataclass
class ResearchResult:
    """Structured output from a MiroThinker research run."""
    topic: str
    raw_findings: str
    entities: list = field(default_factory=list)
    relationships: list = field(default_factory=list)
    key_facts: list = field(default_factory=list)
    sources: list = field(default_factory=list)
    confidence_score: float = 0.0


class MiroThinkerResearcher:
    """
    Wraps MiroThinker to perform deep research and produce
    structured seed material for MiroFish simulations.
    """

    def __init__(self, config: Optional[ResearchConfig] = None):
        self.config = config or ResearchConfig()
        self.client = httpx.AsyncClient(
            base_url=self.config.api_base,
            timeout=self.config.timeout,
            headers={"Authorization": f"Bearer {self.config.api_key}"},
        )

    async def research(
        self,
        topic: str,
        prediction_goal: str,
        context: str = "",
    ) -> ResearchResult:
        """
        Run MiroThinker deep research on a topic.

        Args:
            topic: The subject to research (e.g., "Federal Reserve
                   interest rate decision March 2026")
            prediction_goal: What the simulation aims to predict
                (e.g., "How will markets react to a 25bp cut?")
            context: Optional additional context or constraints

        Returns:
            ResearchResult with structured findings for MiroFish
        """
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_research_prompt(
            topic, prediction_goal, context
        )

        logger.info(f"Starting MiroThinker research on: {topic}")

        start = time.monotonic()
        try:
            response = await self.client.post(
                "/chat/completions",
                json={
                    "model": self.config.model,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "max_tokens": self.config.max_tokens,
                    "temperature": self.config.temperature,
                    "top_p": self.config.top_p,
                    "repetition_penalty": self.config.repetition_penalty,
                },
            )
            response.raise_for_status()
            data = response.json()

            raw_text = data["choices"][0]["message"]["content"]
            result = self._parse_research_output(topic, raw_text)

            duration = time.monotonic() - start
            logger.info(
                "Research completed",
                extra={
                    "topic": topic,
                    "duration_s": round(duration, 2),
                    "entity_count": len(result.entities),
                    "relationship_count": len(result.relationships),
                    "confidence": result.confidence_score,
                    "status": "success",
                },
            )
            return result

        except httpx.TimeoutException:
            duration = time.monotonic() - start
            logger.error(
                f"MiroThinker research timed out after "
                f"{self.config.timeout}s for topic: {topic}",
                extra={
                    "topic": topic,
                    "duration_s": round(duration, 2),
                    "status": "failure",
                },
            )
            raise
        except Exception as e:
            duration = time.monotonic() - start
            logger.error(
                f"MiroThinker research failed: {e}",
                extra={
                    "topic": topic,
                    "duration_s": round(duration, 2),
                    "error": str(e),
                    "status": "failure",
                },
            )
            raise

    def _build_system_prompt(self) -> str:
        return """You are MiroThinker, a deep research agent. Your task is
to conduct thorough research on a given topic and produce structured
findings that will be used to seed a multi-agent social simulation.

Your output must include:
1. ENTITIES: Key people, organizations, events, and concepts involved.
   For each, provide: name, type, description, stance/position, influence level.
2. RELATIONSHIPS: How entities relate to each other.
   For each: source entity, target entity, relationship type, description.
3. KEY_FACTS: Verified factual claims relevant to the prediction goal.
   For each: claim, evidence summary, confidence (high/medium/low).
4. CONTEXT_NARRATIVE: A comprehensive narrative summarizing the
   situation, suitable for grounding AI agent personas.

Output as JSON with keys: entities, relationships, key_facts,
context_narrative, sources."""

    def _build_research_prompt(
        self, topic: str, prediction_goal: str, context: str
    ) -> str:
        prompt = f"""Research Topic: {topic}

Prediction Goal: {prediction_goal}

Research this topic thoroughly. Identify all relevant actors, their
positions, their relationships, and the key dynamics at play. The
findings will seed a simulation of thousands of AI agents who will
role-play these dynamics to predict outcomes.

Focus on:
- Who are the key players and what are their stated positions?
- What are the major points of tension or agreement?
- What historical precedents or patterns are relevant?
- What are the possible outcome scenarios?
- What information would real people in this situation have access to?
"""
        if context:
            prompt += f"\nAdditional Context:\n{context}"
        return prompt

    def _parse_research_output(
        self, topic: str, raw_text: str
    ) -> ResearchResult:
        """Parse MiroThinker's output into structured ResearchResult."""
        result = ResearchResult(topic=topic, raw_findings=raw_text)

        try:
            # Try to extract JSON from the response
            json_start = raw_text.find("{")
            json_end = raw_text.rfind("}") + 1
            if json_start >= 0 and json_end > json_start:
                parsed = json.loads(raw_text[json_start:json_end])
                result.entities = parsed.get("entities", [])
                result.relationships = parsed.get("relationships", [])
                result.key_facts = parsed.get("key_facts", [])
                result.sources = parsed.get("sources", [])
                result.confidence_score = self._calc_confidence(
                    result.key_facts
                )
        except json.JSONDecodeError:
            logger.warning(
                "Could not parse structured JSON from MiroThinker output, "
                "falling back to raw text"
            )

        return result

    def _calc_confidence(self, key_facts: list) -> float:
        """Calculate overall confidence from individual fact scores."""
        if not key_facts:
            return 0.0
        score_map = {"high": 1.0, "medium": 0.6, "low": 0.3}
        scores = [
            score_map.get(f.get("confidence", "low"), 0.3)
            for f in key_facts
        ]
        return sum(scores) / len(scores)

    async def close(self):
        await self.client.aclose()
