# devops_agent/sub_agents/gke_expert/tools.py
"""GKE MCP toolset configuration with dynamic OAuth authentication."""
import google.auth
import google.auth.transport.requests
import httpx
from google.adk.tools.mcp_tool import McpToolset
from google.adk.tools.mcp_tool.mcp_session_manager import StreamableHTTPConnectionParams
from google.genai._interactions import Timeout


def create_authenticated_httpx_client(
    headers: dict[str, str] | None = None,
    timeout: Timeout | None = None,
    auth: httpx.Auth | None = None
) -> httpx.AsyncClient:
    """Create an httpx client with fresh OAuth credentials.
    
    Args:
        headers: Optional headers from the SDK (we merge with auth headers)
        timeout: Optional timeout config
        auth: Optional httpx auth (we override with Google OAuth)
    """
    # Get ADC credentials and refresh them
    credentials, project = google.auth.default(
        scopes=["https://www.googleapis.com/auth/cloud-platform"]
    )
    auth_request = google.auth.transport.requests.Request()
    credentials.refresh(auth_request)
    
    # Merge headers with OAuth bearer token
    merged_headers = dict(headers) if headers else {}
    merged_headers["Authorization"] = f"Bearer {credentials.token}"
    
    # Build timeout config
    timeout_config = httpx.Timeout(300.0)
    if timeout:
        timeout_config = httpx.Timeout(
            timeout.timeout if hasattr(timeout, 'timeout') else 300.0
        )
    
    return httpx.AsyncClient(
        headers=merged_headers,
        timeout=timeout_config
    )


# GKE Remote MCP Server with dynamic auth
gke_mcp_toolset = McpToolset(
    connection_params=StreamableHTTPConnectionParams(
        url="https://container.googleapis.com/mcp",
        httpx_client_factory=create_authenticated_httpx_client
    )
)
