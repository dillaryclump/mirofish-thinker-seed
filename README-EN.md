<div align="center">

<img src="./static/image/MiroFish_logo_compressed.jpeg" alt="MiroFish Logo" width="75%"/>

# MiroFish-DeepSeed

**MiroFish + MiroThinker Deep Research Integration**

*A fork of [MiroFish](https://github.com/666ghj/MiroFish) that replaces manual seed uploads with automated deep research*

> **Status: Experimental** -- This integration has not been fully tested against a live MiroThinker instance or in production. The module structure, API surface, and seed format may change. Use at your own risk and expect rough edges.

[English](./README-EN.md) | [中文文档](./README.md)

</div>

---

## What is this fork?

**MiroFish-DeepSeed** integrates [MiroThinker](https://huggingface.co/miromind-ai/MiroThinker-v1.0-72B) as an automated deep research agent into MiroFish's simulation pipeline. Instead of manually uploading seed documents (PDFs, reports, articles), you provide a **research topic** and **prediction goal** -- MiroThinker researches the topic autonomously and produces structured seed material that flows directly into MiroFish's ontology and simulation steps.

### The problem

MiroFish's simulation quality depends heavily on the seed material you feed it. Manually curating documents for every prediction scenario is time-consuming and introduces human bias in source selection. The seed material often lacks the structured entity/relationship information that produces the best simulations.

### The solution

This fork adds a `mirothinker_seed` module that sits before Step 1 of MiroFish's pipeline:

```
                        ┌─────────────────────────┐
  research_topic ──────>│  MiroThinker Research    │──── structured seed ────┐
  prediction_goal ─────>│  (automated deep search) │                        │
                        └─────────────────────────┘                        v
                                                                ┌──────────────────┐
  uploaded files (PDF/MD/TXT) ─── existing manual path ────────>│  Step 1: Ontology │──> Step 2-5 (unchanged)
                                                                └──────────────────┘
```

- **No files needed**: Provide a topic and goal, MiroThinker handles the research
- **Structured output**: Extracts entities, relationships, key facts, and confidence scores -- exactly what MiroFish needs for high-quality agent personas
- **Graceful fallback**: If MiroThinker is unavailable, falls back to manual upload seamlessly
- **Fully backward-compatible**: The existing file upload flow works exactly as before

### What changed from upstream

| Area | What changed |
|------|-------------|
| `backend/mirothinker_seed/` | New module: researcher, seed builder, config, cost tracker |
| `backend/app/api/graph.py` | Modified ontology endpoint to accept `research_topic`/`prediction_goal` as alternative to file upload |
| `backend/app/config.py` | Added `MIROTHINKER_*` config variables |
| `.env.example` | Added MiroThinker configuration section |
| `backend/requirements.txt` | Added `httpx` dependency |
| `tests/` | Full test suite: unit, integration, comparison, mock server |
| `docker-compose.staging.yml` | Staging stack with sglang-hosted MiroThinker + monitoring |
| `docker-compose.prod.yml` | Production stack with replicas, health checks, nginx |

Steps 2-5 of MiroFish's pipeline (GraphRAG build, environment setup, simulation, report generation) are completely untouched.

---

## ⚡ Overview

**MiroFish** is a next-generation AI prediction engine powered by multi-agent technology. By extracting seed information from the real world (such as breaking news, policy drafts, or financial signals), it automatically constructs a high-fidelity parallel digital world. Within this space, thousands of intelligent agents with independent personalities, long-term memory, and behavioral logic freely interact and undergo social evolution. You can inject variables dynamically from a "God's-eye view" to precisely deduce future trajectories — **rehearse the future in a digital sandbox, and win decisions after countless simulations**.

> You only need to: Provide a research topic and prediction goal (or upload seed materials) and describe your prediction requirements in natural language</br>
> MiroFish will return: A detailed prediction report and a deeply interactive high-fidelity digital world

### Our Vision

MiroFish is dedicated to creating a swarm intelligence mirror that maps reality. By capturing the collective emergence triggered by individual interactions, we break through the limitations of traditional prediction:

- **At the Macro Level**: We are a rehearsal laboratory for decision-makers, allowing policies and public relations to be tested at zero risk
- **At the Micro Level**: We are a creative sandbox for individual users — whether deducing novel endings or exploring imaginative scenarios, everything can be fun, playful, and accessible

From serious predictions to playful simulations, we let every "what if" see its outcome, making it possible to predict anything.

## 🌐 Live Demo

Welcome to visit our online demo environment and experience a prediction simulation on trending public opinion events we've prepared for you: [mirofish-live-demo](https://666ghj.github.io/mirofish-demo/)

## 📸 Screenshots

<div align="center">
<table>
<tr>
<td><img src="./static/image/Screenshot/运行截图1.png" alt="Screenshot 1" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图2.png" alt="Screenshot 2" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图3.png" alt="Screenshot 3" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图4.png" alt="Screenshot 4" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图5.png" alt="Screenshot 5" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图6.png" alt="Screenshot 6" width="100%"/></td>
</tr>
</table>
</div>

## 🎬 Demo Videos

### 1. Wuhan University Public Opinion Simulation + MiroFish Project Introduction

<div align="center">
<a href="https://www.bilibili.com/video/BV1VYBsBHEMY/" target="_blank"><img src="./static/image/武大模拟演示封面.png" alt="MiroFish Demo Video" width="75%"/></a>

Click the image to watch the complete demo video for prediction using BettaFish-generated "Wuhan University Public Opinion Report"
</div>

### 2. Dream of the Red Chamber Lost Ending Simulation

<div align="center">
<a href="https://www.bilibili.com/video/BV1cPk3BBExq" target="_blank"><img src="./static/image/红楼梦模拟推演封面.jpg" alt="MiroFish Demo Video" width="75%"/></a>

Click the image to watch MiroFish's deep prediction of the lost ending based on hundreds of thousands of words from the first 80 chapters of "Dream of the Red Chamber"
</div>

> **Financial Prediction**, **Political News Prediction** and more examples coming soon...

## 🔄 Workflow

0. **Deep Research (DeepSeed)**: MiroThinker automatically researches the topic, extracts entities, relationships, and key facts, producing structured seed material
1. **Graph Building**: Seed extraction & Individual/collective memory injection & GraphRAG construction
2. **Environment Setup**: Entity relationship extraction & Persona generation & Agent configuration injection
3. **Simulation**: Dual-platform parallel simulation & Auto-parse prediction requirements & Dynamic temporal memory updates
4. **Report Generation**: ReportAgent with rich toolset for deep interaction with post-simulation environment
5. **Deep Interaction**: Chat with any agent in the simulated world & Interact with ReportAgent

## 🚀 Quick Start

### Option 1: Source Code Deployment (Recommended)

#### Prerequisites

| Tool | Version | Description | Check Installation |
|------|---------|-------------|-------------------|
| **Node.js** | 18+ | Frontend runtime, includes npm | `node -v` |
| **Python** | ≥3.11, ≤3.12 | Backend runtime | `python --version` |
| **uv** | Latest | Python package manager | `uv --version` |

#### 1. Configure Environment Variables

```bash
# Copy the example configuration file
cp .env.example .env

# Edit the .env file and fill in the required API keys
```

**Required Environment Variables:**

```env
# LLM API Configuration (supports any LLM API with OpenAI SDK format)
# Recommended: Alibaba Qwen-plus model via Bailian Platform: https://bailian.console.aliyun.com/
# High consumption, try simulations with fewer than 40 rounds first
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL_NAME=qwen-plus

# Zep Cloud Configuration
# Free monthly quota is sufficient for simple usage: https://app.getzep.com/
ZEP_API_KEY=your_zep_api_key
```

**MiroThinker Configuration (new in this fork):**

```env
# Enable MiroThinker automated research (set to false for manual upload only)
MIROTHINKER_ENABLED=true

# MiroThinker API endpoint
# Local deployment: http://localhost:1234/v1
# Remote instance: https://your-mirothinker-server/v1
MIROTHINKER_API_BASE=http://localhost:1234/v1
MIROTHINKER_API_KEY=not-needed
MIROTHINKER_MODEL=MiroThinker-1.7

# Research parameters
MIROTHINKER_MAX_TOOL_CALLS=100
MIROTHINKER_TIMEOUT=600
MIROTHINKER_SEED_DIR=data/seeds
MIROTHINKER_SEED_FORMAT=text

# Fall back to manual upload if MiroThinker fails
MIROTHINKER_FALLBACK=true
```

> For local development without a GPU, use the built-in mock server: `python tests/mocks/mock_mirothinker.py`

#### 2. Install Dependencies

```bash
# One-click installation of all dependencies (root + frontend + backend)
npm run setup:all
```

Or install step by step:

```bash
# Install Node dependencies (root + frontend)
npm run setup

# Install Python dependencies (backend, auto-creates virtual environment)
npm run setup:backend
```

#### 3. Start Services

```bash
# Start both frontend and backend (run from project root)
npm run dev
```

**Service URLs:**
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:5001`

**Start Individually:**

```bash
npm run backend   # Start backend only
npm run frontend  # Start frontend only
```

### Option 2: Docker Deployment

```bash
# 1. Configure environment variables (same as source deployment)
cp .env.example .env

# 2. Pull image and start
docker compose up -d
```

Reads `.env` from root directory by default, maps ports `3000 (frontend) / 5001 (backend)`

> Mirror address for faster pulling is provided as comments in `docker-compose.yml`, replace if needed.

## 🧪 Using MiroThinker

### API Usage (MiroThinker Research Path)

Send a `multipart/form-data` request to `POST /api/graph/ontology/generate` with `research_topic` and `prediction_goal` instead of file uploads:

```bash
curl -X POST http://localhost:5001/api/graph/ontology/generate \
  -F "simulation_requirement=Predict market impact of Fed rate decision" \
  -F "research_topic=Federal Reserve interest rate decision March 2026" \
  -F "prediction_goal=How will equity markets react to a 25bp rate cut?" \
  -F "project_name=Fed Rate Prediction"
```

Manual file upload still works exactly as upstream MiroFish.

### Local Development (with mock server)

```bash
# Start mock MiroThinker server (no GPU needed)
pip install fastapi uvicorn
python tests/mocks/mock_mirothinker.py &

# Start MiroFish
npm run dev
```

### Running Tests

```bash
# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run all tests
python -m pytest tests/ -v

# Unit tests only (fast, no external services)
python -m pytest tests/unit/ -v

# Integration tests (needs mock server)
python -m pytest tests/integration/ -v

# Seed quality comparison tests
python -m pytest tests/comparison/ -v
```

### Staging Deployment (with MiroThinker)

```bash
cp .env.example .env.staging
# Edit .env.staging with staging keys

docker compose -f docker-compose.staging.yml up -d
```

Includes sglang-hosted MiroThinker, Prometheus monitoring, and Grafana dashboards.

### Production Deployment

```bash
cp .env.example .env.prod
# Edit .env.prod with production keys

docker compose -f docker-compose.prod.yml up -d
```

**Hardware Requirements:**

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| MiroThinker (30B) | 1x A6000 (48GB) | 2x A6000 |
| MiroThinker (72B) | 1x A100 (80GB) | 2x A100 |
| MiroFish backend | 8 CPU, 32GB RAM | 16 CPU, 64GB RAM |

### Syncing with Upstream

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main

git checkout feat/mirothinker-seed-integration
git rebase main
```

## 📬 Join the Conversation

<div align="center">
<img src="./static/image/QQ群.png" alt="QQ Group" width="60%"/>
</div>

&nbsp;

The MiroFish team is recruiting full-time/internship positions. If you're interested in multi-agent simulation and LLM applications, feel free to send your resume to: **mirofish@shanda.com**

## 📄 Acknowledgments

**MiroFish has received strategic support and incubation from Shanda Group!**

MiroFish's simulation engine is powered by **[OASIS (Open Agent Social Interaction Simulations)](https://github.com/camel-ai/oasis)**, We sincerely thank the CAMEL-AI team for their open-source contributions!

## 📈 Project Statistics

<a href="https://www.star-history.com/#666ghj/MiroFish&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&legend=top-left" />
 </picture>
</a>