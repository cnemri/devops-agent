# devops_agent/sub_agents/gke_expert/agent.py
"""GKE Expert Agent definition."""
from google.adk.agents import Agent
from .tools import gke_mcp_toolset
from .prompts import GKE_EXPERT_INSTRUCTION

gke_expert_agent = Agent(
    name="GKEExpert",
    model="gemini-3-flash-preview",
    instruction=GKE_EXPERT_INSTRUCTION,
    tools=[gke_mcp_toolset]
)
