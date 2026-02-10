# devops_agent/sub_agents/logging_expert/agent.py
"""Cloud Logging Expert agent definition."""
from google.adk.agents import Agent
from .tools import logging_mcp_toolset
from .prompts import LOGGING_EXPERT_INSTRUCTION

logging_expert_agent = Agent(
    name="LoggingExpert",
    model="gemini-3-flash-preview",
    instruction=LOGGING_EXPERT_INSTRUCTION,
    tools=[logging_mcp_toolset]
)
