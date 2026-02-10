# devops_agent/agent.py
"""
DevOps Multi-Agent System - Root Agent

This is the main entry point. It defines the Supervisor (root_agent)
that delegates to sub-agents in the sub_agents/ folder.
"""
from dotenv import load_dotenv
from google.adk.agents import Agent

# Load environment variables
load_dotenv()

# Import sub-agents from the sub_agents folder
from .sub_agents import gke_expert_agent, snow_expert_agent, logging_expert_agent, github_expert_agent
from .prompts import SUPERVISOR_INSTRUCTION

# Define the root agent (Supervisor)
root_agent = Agent(
    name="DevOpsSupervisor",
    model="gemini-3-flash-preview",
    instruction=SUPERVISOR_INSTRUCTION,
    # Sub-agents are passed via sub_agents for multi-agent delegation
    sub_agents=[gke_expert_agent, snow_expert_agent, logging_expert_agent, github_expert_agent]
)
