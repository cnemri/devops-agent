# devops_agent/sub_agents/snow_expert/tools.py
"""ServiceNow MCP toolset configuration."""
import os
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import SseConnectionParams

# ServiceNow MCP Server (Deployed on Cloud Run using SSE)
# Source: https://github.com/echelon-ai-labs/servicenow-mcp
SNOW_MCP_URL = os.getenv("SNOW_MCP_URL", "https://servicenow-mcp-808513141082.us-central1.run.app/sse")

snow_mcp_toolset = McpToolset(
    connection_params=SseConnectionParams(
        url=SNOW_MCP_URL
    )
)
