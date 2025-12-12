"""
Workshop Demo: AI Agent using Remote MCP with Ollama
"""

import os
from dotenv import load_dotenv
from ai_agent_ollama import GitHubMCPAgent
import time

# Load environment variables
load_dotenv()

def print_header(text):
    """Print a nice header"""
    print(f"\n{'='*70}")
    print(f"  {text}")
    print(f"{'='*70}\n")

def main():
    """Run the workshop demo with Ollama"""
    
    print_header("🚀 AI Agent + Remote MCP Demo (Ollama)")
    print("This demo shows an AI agent using GitHub Copilot's Remote MCP server")
    print("Server: api.githubcopilot.com/mcp")
    print("AI Model: Ollama (Local)")
    print()
    
    # Initialize agent
    print("🔧 Initializing AI Agent with Ollama...")
    agent = GitHubMCPAgent(
        github_token=os.getenv("GITHUB_COPILOT_TOKEN"),
        github_owner=os.getenv("GITHUB_OWNER"),
        github_repo=os.getenv("GITHUB_REPO"),
        ollama_model="llama3.2"  # or "mistral", "phi3"
    )
    print("✅ Agent ready!\n")
    
    # Demo 1: Simple branch creation
    print_header("DEMO 1: Create a Branch")
    agent.chat("Create a new branch called 'workshop-demo-branch'")
    time.sleep(2)
    
    # Demo 2: Interactive (Ollama works best with simple, single-step commands)
    print_header("DEMO 2: Interactive Mode")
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