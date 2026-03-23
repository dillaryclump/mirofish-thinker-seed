"""
Mock MiroThinker server for local development.
Returns pre-built research responses so you don't need
a GPU running MiroThinker for frontend/integration work.
"""

from fastapi import FastAPI
from pydantic import BaseModel
import json
import uvicorn

app = FastAPI(title="MiroThinker Mock")


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    model: str
    messages: list[Message]
    max_tokens: int = 4096
    temperature: float = 1.0
    top_p: float = 0.95


MOCK_RESEARCH = {
    "entities": [
        {
            "name": "Federal Reserve",
            "type": "Organization",
            "description": "US central bank",
            "stance": "Considering rate adjustments",
            "influence_level": "high",
        },
        {
            "name": "Jerome Powell",
            "type": "Person",
            "description": "Fed Chair",
            "stance": "Data-dependent approach",
            "influence_level": "high",
        },
        {
            "name": "Wall Street Analysts",
            "type": "Group",
            "description": "Financial market commentators",
            "stance": "Mixed expectations",
            "influence_level": "medium",
        },
    ],
    "relationships": [
        {
            "source": "Jerome Powell",
            "target": "Federal Reserve",
            "type": "LEADS",
            "description": "Chair of the Federal Reserve",
        },
        {
            "source": "Wall Street Analysts",
            "target": "Federal Reserve",
            "type": "MONITORS",
            "description": "Closely watches Fed decisions",
        },
    ],
    "key_facts": [
        {
            "claim": "Inflation remains above 2% target",
            "confidence": "high",
        },
        {
            "claim": "Labor market showing signs of cooling",
            "confidence": "medium",
        },
    ],
    "context_narrative": (
        "The Federal Reserve faces a complex decision environment "
        "with inflation above target but a cooling labor market. "
        "Market participants are divided on the likely outcome."
    ),
    "sources": [
        "Federal Reserve press releases",
        "Bureau of Labor Statistics data",
    ],
}


@app.post("/v1/chat/completions")
async def chat(request: ChatRequest):
    return {
        "choices": [
            {
                "message": {
                    "role": "assistant",
                    "content": json.dumps(MOCK_RESEARCH, indent=2),
                }
            }
        ]
    }


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=1234)
