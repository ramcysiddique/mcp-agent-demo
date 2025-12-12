# Setup Guide: Running MCP Agent Demo with Google Gemini

This guide will help you set up and run the MCP Agent Demo using Google Gemini (free tier) instead of OpenAI.

## Why Gemini?

- **100% Free**: No credit card required
- **Generous Limits**: 60 requests per minute
- **Good Quality**: Comparable to GPT-3.5-turbo
- **Perfect for Workshops**: Reliable and cost-effective

## Step-by-Step Setup

### 1. Install Dependencies

```bash
# Make sure you're in the project directory
cd mcp-agent-demo

# Activate virtual environment (if not already active)
source venv/bin/activate  # macOS/Linux
# or
venv\Scripts\activate  # Windows

# Install updated dependencies
pip install -r requirements.txt
```

### 2. Get Google Gemini API Key (FREE)

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click **"Get API Key"** or **"Create API Key"**
4. Copy your API key (starts with `AIza...`)

**Note**: No credit card required! The free tier includes:
- 60 requests per minute
- 1,500 requests per day
- More than enough for workshops and testing

### 3. Configure Environment Variables

```bash
# Copy the example file
cp .env.example .env

# Edit .env file
nano .env  # or use any text editor
```

Update your `.env` file:
```bash
# Google Gemini API Key (get from https://aistudio.google.com/app/apikey)
GEMINI_API_KEY=AIza...your-key-here

# GitHub Copilot Token (get from https://github.com/settings/tokens)
GITHUB_COPILOT_TOKEN=ghp_...your-token-here

# Your GitHub username
GITHUB_OWNER=your-github-username

# Repository name to use for demos
GITHUB_REPO=test-repo
```

### 4. Create Test Repository

```bash
# Using GitHub CLI
gh repo create test-repo --public

# Or create manually at https://github.com/new
```

### 5. Run the Demo

```bash
python demo.py
```

## What to Expect

The demo will run three scenarios:

1. **Simple Branch Creation**
   - Creates a branch via natural language
   - Shows AI understanding and MCP execution

2. **Complex Workflow**
   - Creates branch + file + pull request
   - Demonstrates multi-step operations

3. **Interactive Mode**
   - Type commands like: "Create a branch called demo"
   - Real-time GitHub operations

## Troubleshooting

### Import Errors
If you see import errors in VSCode, they'll resolve after installing dependencies:
```bash
pip install -r requirements.txt
```

### Gemini API Errors
- **Invalid API Key**: Double-check you copied the full key from AI Studio
- **Rate Limit**: Free tier has 60 requests/min - wait a moment and retry
- **Network Error**: Check your internet connection

### GitHub Copilot MCP Errors
- Verify token has `repo` and `workflow` scopes
- Check token hasn't expired
- Ensure repository exists and you have access

## Cost Comparison

| Service | Cost per Demo Run | Free Tier |
|---------|------------------|-----------|
| **Google Gemini** | $0.00 | 1,500 requests/day |
| OpenAI GPT-3.5 | ~$0.01-0.03 | $5 credit (new accounts) |
| OpenAI GPT-4 | ~$0.10 | $5 credit (new accounts) |

## Workshop Tips

1. **Test Before Workshop**: Run the demo 2-3 times to ensure everything works
2. **Have Backup**: Keep your GitHub token handy in case you need to regenerate
3. **Monitor Limits**: Free tier is generous but keep an eye on request counts
4. **Show Results**: After each demo, show the actual GitHub repository to prove it worked!

## Switching Back to OpenAI

If you want to use OpenAI instead:

1. Edit `demo.py` line 7:
   ```python
   from ai_agent import GitHubMCPAgent  # OpenAI version
   ```

2. Update initialization (line 30):
   ```python
   agent = GitHubMCPAgent(
       openai_api_key=os.getenv("OPENAI_API_KEY"),
       ...
   )
   ```

3. Update `.env`:
   ```bash
   OPENAI_API_KEY=sk-...
   ```

## Next Steps

- Try different natural language commands
- Modify the agent to add more GitHub operations
- Build your own MCP integrations
- Share your workshop experience!

## Resources

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Documentation](https://ai.google.dev/docs)
- [MCP Specification](https://spec.modelcontextprotocol.io/)
- [GitHub API Docs](https://docs.github.com/en/rest)

---

**Ready to go!** 🚀 Run `python demo.py` and watch the AI agent work with Remote MCP!