# DevOps Multi-Agent System

A hierarchical, modular AI agent system for DevOps troubleshooting.

## Project Structure

```
devops_agent/                    # Root Agent (Supervisor)
├── agent.py                     # Root agent definition
├── prompts.py                   # Supervisor instructions
├── tools.py                     # Root-level tools (if any)
├── __init__.py
├── requirements.txt
├── .env.example
├── run_demo.py
│
└── sub_agents/                  # Sub-agents folder
    ├── __init__.py
    │
    ├── gke_expert/              # GKE Specialist
    │   ├── __init__.py
    │   ├── agent.py
    │   ├── tools.py             # GKE Remote MCP
    │   ├── prompts.py
    │   └── sub_agents/          # (Future: nested sub-agents)
    │
    └── snow_expert/             # ServiceNow Specialist
        ├── __init__.py
        ├── agent.py
        ├── tools.py             # SNOW SSE MCP
        ├── prompts.py
        └── sub_agents/          # (Future: nested sub-agents)
```

## Pattern

Each agent folder contains:
- `agent.py` - Agent definition
- `tools.py` - MCP/function tools
- `prompts.py` - System instructions
- `sub_agents/` - Nested sub-agents (recursive)

## Quick Start

```bash
cd devops_agent
# Install dependencies with uv
uv sync
# Set up environment
cp .env.example .env
# Edit .env with your credentials
# Run the agent
uv run adk run
```
