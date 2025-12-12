"""
Remote MCP Client for GitHub Copilot
Connects to api.githubcopilot.com/mcp/
"""

import requests
import json
from typing import Dict, List, Any
from sseclient import SSEClient

class RemoteMCPClient:
    """Client for GitHub Copilot Remote MCP Server"""
    
    def __init__(self, token: str):
        self.base_url = "https://api.githubcopilot.com/mcp"
        self.token = token
        self.headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json"
        }
    
    def list_tools(self) -> List[Dict[str, Any]]:
        """List all available tools from remote MCP server"""
        try:
            response = requests.post(
                f"{self.base_url}/tools/list",
                headers=self.headers,
                json={
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "tools/list",
                    "params": {}
                },
                stream=True
            )
            response.raise_for_status()
            
            # Parse SSE (Server-Sent Events) response
            client = SSEClient(response)
            result_data = None
            
            for event in client.events():
                if event.data:
                    try:
                        result_data = json.loads(event.data)
                    except json.JSONDecodeError:
                        continue
            
            if result_data:
                return result_data.get("result", {}).get("tools", [])
            else:
                print(f"❌ No valid response received")
                return []
        except Exception as e:
            print(f"❌ Error listing tools: {e}")
            return []
    
    def call_tool(self, tool_name: str, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """Call a tool on the remote MCP server"""
        try:
            print(f"🔧 Calling remote MCP tool: {tool_name}")
            print(f"📡 Server: api.githubcopilot.com/mcp")
            print(f"📦 Arguments: {json.dumps(arguments, indent=2)}")
            
            response = requests.post(
                f"{self.base_url}/tools/call",
                headers=self.headers,
                json={
                    "jsonrpc": "2.0",
                    "id": 1,
                    "method": "tools/call",
                    "params": {
                        "name": tool_name,
                        "arguments": arguments
                    }
                },
                stream=True
            )
            response.raise_for_status()
            
            # Parse SSE (Server-Sent Events) response
            client = SSEClient(response)
            result_data = None
            
            for event in client.events():
                if event.data:
                    try:
                        result_data = json.loads(event.data)
                        # Get the last valid result
                    except json.JSONDecodeError:
                        continue
            
            if result_data:
                # Print the actual response for debugging
                print(f"📥 MCP Response: {json.dumps(result_data, indent=2)}")
                
                # Check for errors in the response
                if "error" in result_data:
                    print(f"❌ MCP Error: {result_data['error']}")
                    return {"error": result_data["error"]}
                
                # Check if result has isError flag
                result = result_data.get("result", {})
                if isinstance(result, dict) and result.get("isError"):
                    error_msg = result.get("content", [{}])[0].get("text", "Unknown error")
                    print(f"❌ MCP Error: {error_msg}")
                    return {"error": error_msg}
                
                print(f"✅ Remote MCP call successful!")
                return result_data.get("result", result_data)
            else:
                print(f"❌ No valid response received")
                return {"error": "No valid response"}
            
        except Exception as e:
            print(f"❌ Error calling tool: {e}")
            return {"error": str(e)}
    
    def create_branch(self, owner: str, repo: str, branch: str, from_branch: str = "main") -> Dict:
        """Create a branch via remote MCP"""
        return self.call_tool("create_branch", {
            "owner": owner,
            "repo": repo,
            "branch": branch,
            "from_branch": from_branch
        })
    
    def create_or_update_file(self, owner: str, repo: str, path: str, 
                             content: str, message: str, branch: str) -> Dict:
        """Create or update a file via remote MCP"""
        return self.call_tool("create_or_update_file", {
            "owner": owner,
            "repo": repo,
            "path": path,
            "content": content,
            "message": message,
            "branch": branch
        })
    
    def create_pull_request(self, owner: str, repo: str, title: str,
                           head: str, base: str, body: str = "") -> Dict:
        """Create a pull request via remote MCP"""
        return self.call_tool("create_pull_request", {
            "owner": owner,
            "repo": repo,
            "title": title,
            "head": head,
            "base": base,
            "body": body
        })

# Made with Bob
