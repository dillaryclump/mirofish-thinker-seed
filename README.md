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

## ⚡ 项目概述

**MiroFish** 是一款基于多智能体技术的新一代 AI 预测引擎。通过提取现实世界的种子信息（如突发新闻、政策草案、金融信号），自动构建出高保真的平行数字世界。在此空间内，成千上万个具备独立人格、长期记忆与行为逻辑的智能体进行自由交互与社会演化。你可透过「上帝视角」动态注入变量，精准推演未来走向——**让未来在数字沙盘中预演，助决策在百战模拟后胜出**。

> 你只需：提供研究主题和预测目标（或上传种子材料），并用自然语言描述预测需求</br>
> MiroFish 将返回：一份详尽的预测报告，以及一个可深度交互的高保真数字世界

### 我们的愿景

MiroFish 致力于打造映射现实的群体智能镜像，通过捕捉个体互动引发的群体涌现，突破传统预测的局限：

- **于宏观**：我们是决策者的预演实验室，让政策与公关在零风险中试错
- **于微观**：我们是个人用户的创意沙盘，无论是推演小说结局还是探索脑洞，皆可有趣、好玩、触手可及

从严肃预测到趣味仿真，我们让每一个如果都能看见结果，让预测万物成为可能。

## 🌐 在线体验

欢迎访问在线 Demo 演示环境，体验我们为你准备的一次关于热点舆情事件的推演预测：[mirofish-live-demo](https://666ghj.github.io/mirofish-demo/)

## 📸 系统截图

<div align="center">
<table>
<tr>
<td><img src="./static/image/Screenshot/运行截图1.png" alt="截图1" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图2.png" alt="截图2" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图3.png" alt="截图3" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图4.png" alt="截图4" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图5.png" alt="截图5" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图6.png" alt="截图6" width="100%"/></td>
</tr>
</table>
</div>

## 🎬 演示视频

### 1. 武汉大学舆情推演预测 + MiroFish项目讲解

<div align="center">
<a href="https://www.bilibili.com/video/BV1VYBsBHEMY/" target="_blank"><img src="./static/image/武大模拟演示封面.png" alt="MiroFish Demo Video" width="75%"/></a>

点击图片查看使用微舆BettaFish生成的《武大舆情报告》进行预测的完整演示视频
</div>

### 2. 《红楼梦》失传结局推演预测

<div align="center">
<a href="https://www.bilibili.com/video/BV1cPk3BBExq" target="_blank"><img src="./static/image/红楼梦模拟推演封面.jpg" alt="MiroFish Demo Video" width="75%"/></a>

点击图片查看基于《红楼梦》前80回数十万字，MiroFish深度预测失传结局
</div>

> **金融方向推演预测**、**时政要闻推演预测**等示例陆续更新中...

## 🔄 工作流程

0. **深度研究 (DeepSeed)**: MiroThinker 自动研究主题，提取实体、关系、关键事实，生成结构化种子材料
1. **图谱构建**：种子材料提取 & 个体与群体记忆注入 & GraphRAG构建
2. **环境搭建**：实体关系抽取 & 人设生成 & 环境配置Agent注入仿真参数
3. **开始模拟**：双平台并行模拟 & 自动解析预测需求 & 动态更新时序记忆
4. **报告生成**：ReportAgent拥有丰富的工具集与模拟后环境进行深度交互
5. **深度互动**：与模拟世界中的任意一位进行对话 & 与ReportAgent进行对话

## 🚀 快速开始

### 一、源码部署（推荐）

#### 前置要求

| 工具 | 版本要求 | 说明 | 安装检查 |
|------|---------|------|---------|
| **Node.js** | 18+ | 前端运行环境，包含 npm | `node -v` |
| **Python** | ≥3.11, ≤3.12 | 后端运行环境 | `python --version` |
| **uv** | 最新版 | Python 包管理器 | `uv --version` |

#### 1. 配置环境变量

```bash
# 复制示例配置文件
cp .env.example .env

# 编辑 .env 文件，填入必要的 API 密钥
```

**必需的环境变量：**

```env
# LLM API配置（支持 OpenAI SDK 格式的任意 LLM API）
# 推荐使用阿里百炼平台qwen-plus模型：https://bailian.console.aliyun.com/
# 注意消耗较大，可先进行小于40轮的模拟尝试
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL_NAME=qwen-plus

# Zep Cloud 配置
# 每月免费额度即可支撑简单使用：https://app.getzep.com/
ZEP_API_KEY=your_zep_api_key
```

**MiroThinker 配置 (本 fork 新增)：**

```env
# 启用 MiroThinker 自动研究 (设为 false 则仅使用手动上传)
MIROTHINKER_ENABLED=true

# MiroThinker API 端点
# 本地部署: http://localhost:1234/v1
# 远程实例: https://your-mirothinker-server/v1
MIROTHINKER_API_BASE=http://localhost:1234/v1
MIROTHINKER_API_KEY=not-needed
MIROTHINKER_MODEL=MiroThinker-1.7

# 研究参数
MIROTHINKER_MAX_TOOL_CALLS=100
MIROTHINKER_TIMEOUT=600
MIROTHINKER_SEED_DIR=data/seeds
MIROTHINKER_SEED_FORMAT=text

# MiroThinker 失败时回退到手动上传
MIROTHINKER_FALLBACK=true
```

> 本地开发时无需 GPU，可使用内置 mock 服务器：`python tests/mocks/mock_mirothinker.py`

#### 2. 安装依赖

```bash
# 一键安装所有依赖（根目录 + 前端 + 后端）
npm run setup:all
```

或者分步安装：

```bash
# 安装 Node 依赖（根目录 + 前端）
npm run setup

# 安装 Python 依赖（后端，自动创建虚拟环境）
npm run setup:backend
```

#### 3. 启动服务

```bash
# 同时启动前后端（在项目根目录执行）
npm run dev
```

**服务地址：**
- 前端：`http://localhost:3000`
- 后端 API：`http://localhost:5001`

**单独启动：**

```bash
npm run backend   # 仅启动后端
npm run frontend  # 仅启动前端
```

### 二、Docker 部署

```bash
# 1. 配置环境变量（同源码部署）
cp .env.example .env

# 2. 拉取镜像并启动
docker compose up -d
```

默认会读取根目录下的 `.env`，并映射端口 `3000（前端）/5001（后端）`

> 在 `docker-compose.yml` 中已通过注释提供加速镜像地址，可按需替换

## 🧪 MiroThinker 使用方式

### API 调用 (MiroThinker 研究路径)

向 `POST /api/graph/ontology/generate` 发送 `multipart/form-data` 请求，使用 `research_topic` 和 `prediction_goal` 代替文件上传：

```bash
curl -X POST http://localhost:5001/api/graph/ontology/generate \
  -F "simulation_requirement=预测美联储降息对市场的影响" \
  -F "research_topic=Federal Reserve interest rate decision March 2026" \
  -F "prediction_goal=How will equity markets react to a 25bp rate cut?" \
  -F "project_name=Fed Rate Prediction"
```

手动文件上传仍然完全支持，与上游 MiroFish 用法相同。

### 本地开发 (使用 mock 服务器)

```bash
# 启动 mock MiroThinker 服务器 (无需 GPU)
pip install fastapi uvicorn
python tests/mocks/mock_mirothinker.py &

# 启动 MiroFish
npm run dev
```

### 运行测试

```bash
# 安装测试依赖
pip install pytest pytest-asyncio httpx

# 运行所有测试
python -m pytest tests/ -v

# 仅运行单元测试 (快速，无需外部服务)
python -m pytest tests/unit/ -v

# 运行集成测试 (需要 mock 服务器)
python -m pytest tests/integration/ -v

# 运行种子质量对比测试
python -m pytest tests/comparison/ -v
```

### Staging 部署 (含 MiroThinker)

```bash
cp .env.example .env.staging
# 编辑 .env.staging 填入 staging 密钥

docker compose -f docker-compose.staging.yml up -d
```

Staging 环境包含 sglang 托管的 MiroThinker、Prometheus 监控和 Grafana 面板。

### Production 部署

```bash
cp .env.example .env.prod
# 编辑 .env.prod 填入生产密钥

docker compose -f docker-compose.prod.yml up -d
```

**硬件要求：**

| 组件 | 最低配置 | 推荐配置 |
|------|---------|---------|
| MiroThinker (30B) | 1x A6000 (48GB) | 2x A6000 |
| MiroThinker (72B) | 1x A100 (80GB) | 2x A100 |
| MiroFish 后端 | 8 CPU, 32GB RAM | 16 CPU, 64GB RAM |

### 与上游同步

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main

git checkout feat/mirothinker-seed-integration
git rebase main
```

## 📬 更多交流

<div align="center">
<img src="./static/image/QQ群.png" alt="QQ交流群" width="60%"/>
</div>

&nbsp;

MiroFish团队长期招募全职/实习，如果你对多Agent应用感兴趣，欢迎投递简历至：**mirofish@shanda.com**

## 📄 致谢

**MiroFish 得到了盛大集团的战略支持和孵化！**

MiroFish 的仿真引擎由 **[OASIS](https://github.com/camel-ai/oasis)** 驱动，我们衷心感谢 CAMEL-AI 团队的开源贡献！

## 📈 项目统计

<a href="https://www.star-history.com/#666ghj/MiroFish&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&theme=dark&legend=top-left" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=666ghj/MiroFish&type=date&legend=top-left" />
 </picture>
</a>
