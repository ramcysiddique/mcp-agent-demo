"""
AI Agent that uses Remote MCP to interact with GitHub
Uses Google Gemini with function calling
"""

import google.generativeai as genai
import json
from typing import Dict, Any
from remote_mcp_client import RemoteMCPClient

class GitHubMCPAgent:
    """AI Agent that uses Remote MCP for GitHub operations"""
    
    def __init__(self, gemini_api_key: str, github_token: str, 
                 github_owner: str, github_repo: str):
        genai.configure(api_key=gemini_api_key)
        self.model = genai.GenerativeModel('models/gemini-2.5-pro')
        self.mcp_client = RemoteMCPClient(github_token)
        self.github_owner = github_owner
        self.github_repo = github_repo
        
        # Define available functions for Gemini
        self.tools = [
            {
                "function_declarations": [
                    {
                        "name": "create_branch",
                        "description": "Create a new branch in the GitHub repository via Remote MCP",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "branch_name": {
                                    "type": "string",
                                    "description": "Name of the branch to create"
                                },
                                "from_branch": {
                                    "type": "string",
                                    "description": "Base branch to create from (default: main)"
                                }
                            },
                            "required": ["branch_name"]
                        }
                    },
                    {
                        "name": "create_file",
                        "description": "Create or update a file in the repository via Remote MCP",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "file_path": {
                                    "type": "string",
                                    "description": "Path of the file to create"
                                },
                                "content": {
                                    "type": "string",
                                    "description": "Content of the file"
                                },
                                "branch": {
                                    "type": "string",
                                    "description": "Branch to create file in"
                                },
                                "commit_message": {
                                    "type": "string",
                                    "description": "Commit message"
                                }
                            },
                            "required": ["file_path", "content", "branch", "commit_message"]
                        }
                    },
                    {
                        "name": "create_pull_request",
                        "description": "Create a pull request via Remote MCP",
                        "parameters": {
                            "type": "object",
                            "properties": {
                                "title": {
                                    "type": "string",
                                    "description": "PR title"
                                },
                                "head_branch": {
                                    "type": "string",
                                    "description": "Branch with changes"
                                },
                                "base_branch": {
                                    "type": "string",
                                    "description": "Branch to merge into (default: main)"
                                },
                                "description": {
                                    "type": "string",
                                    "description": "PR description"
                                }
                            },
                            "required": ["title", "head_branch"]
                        }
                    }
                ]
            }
        ]
    
    def execute_function(self, function_name: str, arguments: Dict[str, Any]) -> str:
        """Execute a function by calling Remote MCP"""
        
        print(f"\n{'='*60}")
        print(f"🤖 AI Agent executing: {function_name}")
        print(f"📡 Via Remote MCP: api.githubcopilot.com/mcp")
        print(f"{'='*60}\n")
        
        if function_name == "create_branch":
            result = self.mcp_client.create_branch(
                owner=self.github_owner,
                repo=self.github_repo,
                branch=arguments["branch_name"],
                from_branch=arguments.get("from_branch", "main")
            )
            return f"✅ Branch '{arguments['branch_name']}' created successfully via Remote MCP!"
        
        elif function_name == "create_file":
            result = self.mcp_client.create_or_update_file(
                owner=self.github_owner,
                repo=self.github_repo,
                path=arguments["file_path"],
                content=arguments["content"],
                message=arguments["commit_message"],
                branch=arguments["branch"]
            )
            return f"✅ File '{arguments['file_path']}' created successfully via Remote MCP!"
        
        elif function_name == "create_pull_request":
            result = self.mcp_client.create_pull_request(
                owner=self.github_owner,
                repo=self.github_repo,
                title=arguments["title"],
                head=arguments["head_branch"],
                base=arguments.get("base_branch", "main"),
                body=arguments.get("description", "")
            )
            return f"✅ Pull request created successfully via Remote MCP!"
        
        return "❌ Unknown function"
    
    def chat(self, user_message: str) -> str:
        """Process user message and execute GitHub operations via Remote MCP"""
        
        print(f"\n{'='*60}")
        print(f"👤 User: {user_message}")
        print(f"{'='*60}\n")
        
        system_instruction = f"""You are a helpful AI assistant that can perform GitHub operations 
via Remote MCP (Model Context Protocol). You have access to a Remote MCP server at 
api.githubcopilot.com/mcp that provides GitHub tools.

Repository: {self.github_owner}/{self.github_repo}

When the user asks you to do something with GitHub, use the available functions to 
accomplish the task via Remote MCP. Always explain what you're doing."""
        
        # Create chat with tools
        chat = self.model.start_chat(enable_automatic_function_calling=False)
        
        # First API call - let Gemini decide what to do
        print("🤔 AI Agent thinking...")
        response = chat.send_message(
            f"{system_instruction}\n\nUser request: {user_message}",
            tools=self.tools
        )
        
        # Check if Gemini wants to call a function
        # Gemini may return multiple parts: text explanation + function_call
        has_function_call = False
        function_call_part = None
        
        for part in response.candidates[0].content.parts:
            try:
                which_field = part._pb.WhichOneof('data')
                if which_field == 'function_call':
                    has_function_call = True
                    function_call_part = part
                    break
            except (AttributeError, Exception):
                pass
        
        if has_function_call and function_call_part:
            function_call = function_call_part.function_call
            function_name = function_call.name
            function_args = dict(function_call.args)
            
            print(f"🎯 AI Agent decided to use: {function_name}")
            print(f"📋 With arguments: {json.dumps(function_args, indent=2)}\n")
            
            # Execute the function via Remote MCP
            function_result = self.execute_function(function_name, function_args)
            
            # Send result back to Gemini for final response
            response = chat.send_message(
                genai.protos.Content(
                    parts=[genai.protos.Part(
                        function_response=genai.protos.FunctionResponse(
                            name=function_name,
                            response={"result": function_result}
                        )
                    )]
                )
            )
            
            final_message = response.text
            
            print(f"\n{'='*60}")
            print(f"🤖 AI Agent: {final_message}")
            print(f"{'='*60}\n")
            
            return final_message
        
        else:
            # No function call needed
            response_text = response.text
            print(f"\n{'='*60}")
            print(f"🤖 AI Agent: {response_text}")
            print(f"{'='*60}\n")
            return response_text

# Made with Bob