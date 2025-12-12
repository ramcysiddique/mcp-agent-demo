"""
AI Agent that uses Remote MCP to interact with GitHub
Uses Ollama (local LLM) with function calling
"""

import requests
import json
from typing import Dict, Any
from remote_mcp_client import RemoteMCPClient

class GitHubMCPAgent:
    """AI Agent that uses Remote MCP for GitHub operations"""
    
    def __init__(self, github_token: str, github_owner: str, github_repo: str,
                 ollama_model: str = "llama3.2", ollama_url: str = "http://localhost:11434"):
        self.ollama_url = ollama_url
        self.ollama_model = ollama_model
        self.mcp_client = RemoteMCPClient(github_token)
        self.github_owner = github_owner
        self.github_repo = github_repo
        
        # Dynamically fetch available tools from MCP server
        print("🔍 Fetching available tools from Remote MCP...")
        self.tools = self._fetch_and_convert_tools()
        print(f"✅ Loaded {len(self.tools)} tools from MCP server\n")
    
    def _fetch_and_convert_tools(self):
        """Fetch tools from MCP server and convert to Ollama format"""
        mcp_tools = self.mcp_client.list_tools()
        
        converted_tools = []
        for tool in mcp_tools:
            # Convert MCP tool format to Ollama function format
            converted_tool = {
                "type": "function",
                "function": {
                    "name": tool.get("name", ""),
                    "description": tool.get("description", ""),
                    "parameters": tool.get("inputSchema", {})
                }
            }
            converted_tools.append(converted_tool)
        
        return converted_tools
    
    def execute_function(self, function_name: str, arguments: Dict[str, Any]) -> str:
        """Execute a function by calling Remote MCP"""
        
        print(f"\n{'='*60}")
        print(f"🤖 AI Agent executing: {function_name}")
        print(f"📡 Via Remote MCP: api.githubcopilot.com/mcp")
        print(f"{'='*60}\n")
        
        # Add owner and repo to arguments if not present
        if "owner" not in arguments:
            arguments["owner"] = self.github_owner
        if "repo" not in arguments:
            arguments["repo"] = self.github_repo
        
        # Map parameter names to what MCP server expects
        if "branch_name" in arguments:
            arguments["branch"] = arguments.pop("branch_name")
        if "from_branch" not in arguments and function_name == "create_branch":
            arguments["from_branch"] = "main"
        
        # Call the MCP tool directly
        result = self.mcp_client.call_tool(function_name, arguments)
        
        if "error" in result:
            return f"❌ Error: {result['error']}"
        
        return f"✅ {function_name} executed successfully via Remote MCP!"
    
    def chat(self, user_message: str) -> str:
        """Process user message and execute GitHub operations via Remote MCP"""
        
        print(f"\n{'='*60}")
        print(f"👤 User: {user_message}")
        print(f"{'='*60}\n")
        
        # Build tool list from actual MCP tools
        tool_descriptions = []
        for tool in self.tools:
            func = tool.get("function", {})
            name = func.get("name", "")
            desc = func.get("description", "")
            params = func.get("parameters", {}).get("properties", {})
            param_list = ", ".join(params.keys())
            tool_descriptions.append(f"- {name}({param_list}): {desc}")
        
        tools_text = "\n".join(tool_descriptions[:10])  # Show first 10 tools
        
        system_prompt = f"""You are a helpful AI assistant that can perform GitHub operations
via Remote MCP (Model Context Protocol). You have access to a Remote MCP server at
api.githubcopilot.com/mcp that provides GitHub tools.

Repository: {self.github_owner}/{self.github_repo}

IMPORTANT: You MUST use the EXACT function names listed below. Do NOT make up function names.

Available functions from MCP server:
{tools_text}

When the user asks you to do something, respond with a function call using the EXACT function name from the list above.

Respond with a function call in JSON format like:
{{"function": "create_branch", "arguments": {{"branch": "my-branch", "owner": "{self.github_owner}", "repo": "{self.github_repo}"}}}}

Remember: Use ONLY the function names listed above. Do not invent new function names."""
        
        # Call Ollama API
        print("🤔 AI Agent thinking...")
        try:
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.ollama_model,
                    "prompt": f"{system_prompt}\n\nUser: {user_message}\n\nAssistant:",
                    "stream": False
                }
            )
            response.raise_for_status()
            result = response.json()
            response_text = result.get("response", "")
            
            # Try to parse function call from response
            try:
                # Look for JSON in the response
                start = response_text.find("{")
                end = response_text.rfind("}") + 1
                if start >= 0 and end > start:
                    json_str = response_text[start:end]
                    function_call = json.loads(json_str)
                    
                    if "function" in function_call and "arguments" in function_call:
                        function_name = function_call["function"]
                        function_args = function_call["arguments"]
                        
                        print(f"🎯 AI Agent decided to use: {function_name}")
                        print(f"📋 With arguments: {json.dumps(function_args, indent=2)}\n")
                        
                        # Execute the function
                        function_result = self.execute_function(function_name, function_args)
                        
                        # Get final response
                        final_response = requests.post(
                            f"{self.ollama_url}/api/generate",
                            json={
                                "model": self.ollama_model,
                                "prompt": f"The function {function_name} was executed successfully. Result: {function_result}\n\nProvide a brief confirmation to the user.",
                                "stream": False
                            }
                        )
                        final_text = final_response.json().get("response", function_result)
                        
                        print(f"\n{'='*60}")
                        print(f"🤖 AI Agent: {final_text}")
                        print(f"{'='*60}\n")
                        
                        return final_text
            except (json.JSONDecodeError, KeyError):
                pass
            
            # No function call, just return the response
            print(f"\n{'='*60}")
            print(f"🤖 AI Agent: {response_text}")
            print(f"{'='*60}\n")
            return response_text
            
        except Exception as e:
            error_msg = f"Error communicating with Ollama: {e}"
            print(f"❌ {error_msg}")
            return error_msg

# Made with Bob