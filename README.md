# MCP Agent Demo - AI Agent Using Remote MCP

This demo shows an AI agent using GitHub Copilot's Remote MCP server to perform GitHub operations via natural language.

## Architecture

```
User: "Create a branch called demo"
    ↓
AI Agent (OpenAI GPT-4)
    ↓
Remote MCP Client
    ↓ HTTPS
api.githubcopilot.com/mcp/
    ↓
GitHub API
    ↓
Branch Created! ✅
```

## Setup

### 1. Install Python Dependencies

```bash
cd mcp-agent-demo

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Get API Keys

**OpenAI API Key:**
- Go to https://platform.openai.com/api-keys
- Create new key
- Free tier: $5 credit for new accounts

**GitHub Copilot Token:**
- Go to https://github.com/settings/tokens
- Generate new token (classic)
- Scopes: `repo`, `workflow`

### 3. Configure Environment

```bash
# Copy example env file
cp .env.example .env

# Edit .env and add your keys
nano .env  # or use any text editor
```

Your `.env` should look like:
```
OPENAI_API_KEY=sk-...
GITHUB_COPILOT_TOKEN=ghp_...
GITHUB_OWNER=your-username
GITHUB_REPO=test-repo
```

### 4. Create Test Repository

```bash
# Create a test repository on GitHub
gh repo create test-repo --public
# Or create manually at https://github.com/new
```

## Running the Demo

### Run Full Demo

```bash
python demo.py
```

This will run three demos:
1. Simple branch creation
2. Complex workflow (branch + file + PR)
3. Interactive mode

### Test Individual Components

**Test Remote MCP Client:**
```bash
python -c "from remote_mcp_client import RemoteMCPClient; \
import os; from dotenv import load_dotenv; load_dotenv(); \
client = RemoteMCPClient(os.getenv('GITHUB_COPILOT_TOKEN')); \
print('Tools:', [t['name'] for t in client.list_tools()])"
```

**Test AI Agent:**
```bash
python -c "from ai_agent import GitHubMCPAgent; \
import os; from dotenv import load_dotenv; load_dotenv(); \
agent = GitHubMCPAgent(os.getenv('OPENAI_API_KEY'), \
os.getenv('GITHUB_COPILOT_TOKEN'), \
os.getenv('GITHUB_OWNER'), \
os.getenv('GITHUB_REPO')); \
agent.chat('Create a branch called test-branch')"
```

## Workshop Demo Script

### Part 1: Show the Code (3 min)

1. Open `remote_mcp_client.py`
   - Show the Remote MCP URL: `api.githubcopilot.com/mcp`
   - Explain it's a remote server, not local

2. Open `ai_agent.py`
   - Show GPT-4 function calling
   - Show how it decides which MCP tool to use

### Part 2: Run Demo 1 - Simple Branch (3 min)

```bash
python demo.py
```

Watch the output:
- AI understands "Create a branch"
- Decides to use `create_branch` function
- Calls Remote MCP
- Shows success

**Switch to browser, show the branch in GitHub!**

### Part 3: Run Demo 2 - Complex Workflow (5 min)

The demo continues automatically:
- Creates branch
- Creates file
- Creates PR

**Show the PR in GitHub with the README file!**

### Part 4: Interactive Demo (4 min)

Try commands like:
- "Create a branch called demo-from-audience"
- "Create a file called hello.txt with content 'Hello Workshop!'"

**Show results in GitHub after each command!**

## Key Talking Points

### Emphasize Remote Nature:
- "Notice the URL: api.githubcopilot.com/mcp"
- "This is NOT running on my laptop"
- "Every call goes over the internet"
- "This is production Remote MCP"

### Show AI Understanding:
- "The AI understood natural language"
- "It decided which tools to call"
- "It broke down complex requests"
- "This is AI + MCP working together"

### Highlight Benefits:
- "Multiple clients can use the same remote server"
- "Scalable and production-ready"
- "This is how you'd deploy in your organization"

## Troubleshooting

### Import Errors
The import errors you see in VSCode are normal - they'll resolve once you install the packages:
```bash
pip install -r requirements.txt
```

### OpenAI API Errors
- Check your API key is correct
- Ensure you have credits ($5 free for new accounts)
- Try using `gpt-3.5-turbo` instead of `gpt-4` (cheaper)

### GitHub Copilot MCP Errors
- Verify your token has `repo` and `workflow` scopes
- Check the token hasn't expired
- Ensure you have access to GitHub Copilot

### Network Errors
- Check your internet connection
- Verify firewall isn't blocking requests
- Try with a different network

## Cost Estimate

- **OpenAI API**: ~$0.10 per demo run (using GPT-4)
- **GitHub Copilot MCP**: Free (included with GitHub Copilot)

## Files

- `remote_mcp_client.py` - Client for GitHub Copilot Remote MCP
- `ai_agent.py` - AI agent with GPT-4 function calling
- `demo.py` - Workshop demo script
- `requirements.txt` - Python dependencies
- `.env.example` - Environment variables template
- `README.md` - This file

## Next Steps

1. Run the demo
2. Modify the agent to add more functions
3. Try different natural language commands
4. Build your own MCP integrations

## Resources

- MCP Spec: https://spec.modelcontextprotocol.io/
- OpenAI API: https://platform.openai.com/docs
- GitHub API: https://docs.github.com/en/rest

Good luck with your workshop! 🚀