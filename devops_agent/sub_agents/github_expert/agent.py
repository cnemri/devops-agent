# devops_agent/sub_agents/github_expert/agent.py
"""GitHub Expert Agent definition."""
from google.adk.agents import Agent
from .tools import github_mcp_toolset
from .prompts import GITHUB_EXPERT_INSTRUCTION

github_expert_agent = Agent(
    name="GitHubExpert",
    model="gemini-3-flash-preview",
    instruction=GITHUB_EXPERT_INSTRUCTION,
    tools=[github_mcp_toolset]
)
