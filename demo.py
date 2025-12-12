"""
Workshop Demo: AI Agent using Remote MCP
"""

import os
from dotenv import load_dotenv
from ai_agent_gemini import GitHubMCPAgent
import time

# Load environment variables
load_dotenv()

def print_header(text):
    """Print a nice header"""
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def main():
    """Run the workshop demo"""
    
    print_header("🚀 AI Agent + Remote MCP Demo")
    print("This demo shows an AI agent using GitHub Copilot's Remote MCP server")
    print("Server: api.githubcopilot.com/mcp")
    print()
    
    # Initialize agent
    print("🔧 Initializing AI Agent with Google Gemini...")
    agent = GitHubMCPAgent(
        gemini_api_key=os.getenv("GEMINI_API_KEY"),
        github_token=os.getenv("GITHUB_COPILOT_TOKEN"),
        github_owner=os.getenv("GITHUB_OWNER"),
        github_repo=os.getenv("GITHUB_REPO")
    )
    print("✅ Agent ready!\n")
    
    # Demo 1: Simple branch creation
    print_header("DEMO 1: Create a Branch")
    agent.chat("Create a new branch called 'workshop-demo-branch'")
    time.sleep(2)
    
    # Demo 2: Complex workflow
    print_header("DEMO 2: Complex Workflow")
    agent.chat("""Create a branch called 'feature-readme', then create a README.md 
file in that branch with content 'This is a demo from the MCP workshop', 
and finally create a pull request to merge it to main""")
    time.sleep(2)
    
    # Demo 3: Interactive
    print_header("DEMO 3: Interactive Mode")
    print("You can now chat with the agent!")
    print("Type 'exit' to quit\n")
    
    while True:
        user_input = input("👤 You: ")
        if user_input.lower() in ['exit', 'quit', 'q']:
            print("\n👋 Goodbye!")
            break
        
        if user_input.strip():
            agent.chat(user_input)

if __name__ == "__main__":
    main()

# Made with Bob
