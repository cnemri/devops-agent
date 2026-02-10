# devops_agent/sub_agents/snow_expert/agent.py
"""ServiceNow Expert Agent definition."""
from google.adk.agents import Agent
from .tools import snow_mcp_toolset
from .prompts import SNOW_EXPERT_INSTRUCTION

snow_expert_agent = Agent(
    name="ServiceNowExpert",
    model="gemini-3-flash-preview",
    instruction=SNOW_EXPERT_INSTRUCTION,
    tools=[snow_mcp_toolset]
)
