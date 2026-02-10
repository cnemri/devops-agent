# devops_agent/sub_agents/github_expert/tools.py
"""GitHub MCP toolset configuration."""
import os
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPServerParams

# GitHub MCP Server (Remote - hosted by GitHub)
# Requires a GitHub Personal Access Token (PAT)
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN", "")

github_mcp_toolset = McpToolset(
    connection_params=StreamableHTTPServerParams(
        url="https://api.githubcopilot.com/mcp/",
        headers={
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "X-MCP-Toolsets": "repos,issues,pull_requests,actions,code_security",
        },
    ),
)
