# Setup Guide: Running MCP Agent Demo with Ollama (100% Free!)

This guide will help you set up and run the MCP Agent Demo using Ollama - a completely free, local AI solution with no quotas or API costs.

## Why Ollama?

- **100% Free**: No API costs, no credit cards
- **No Quotas**: Unlimited requests
- **Offline**: Works without internet (after model download)
- **Privacy**: All processing happens locally
- **Perfect for Workshops**: No rate limits or costs

## Step-by-Step Setup

### 1. Install Ollama

```bash
# On macOS
brew install ollama

# Or download from https://ollama.ai
```

### 2. Start Ollama Server

```bash
# Start the Ollama service
ollama serve
```

Keep this terminal running in the background.

### 3. Pull a Model

In a new terminal:

```bash
# Recommended: Llama 3.2 (good balance of speed and quality)
ollama pull llama3.2

# Alternatives:
# ollama pull mistral      # Faster, smaller
# ollama pull phi3         # Very fast, good for demos
```

**Model sizes:**
- `llama3.2`: ~2GB download, uses ~4GB RAM
- `mistral`: ~4GB download, uses ~6GB RAM  
- `phi3`: ~2GB download, uses ~3GB RAM

### 4. Install Python Dependencies

```bash
cd mcp-agent-demo

# Activate virtual environment
source venv/bin/activate  # macOS/Linux

# Install dependencies (including SSE client)
pip install -r requirements.txt
```

### 5. Configure Environment

Your `.env` file only needs GitHub credentials (no AI API key needed!):

```bash
# GitHub Personal Access Token (classic)
GITHUB_COPILOT_TOKEN=ghp_...your-token-here

# Your GitHub username
GITHUB_OWNER=your-github-username

# Repository name
GITHUB_REPO=mcp-demo
```

### 6. Verify Setup

Test that Ollama is working:

```bash
# Test Ollama
curl http://localhost:11434/api/generate -d '{
  "model": "llama3.2",
  "prompt": "Hello!",
  "stream": false
}'
```

### 7. Run the Demo

```bash
python demo_ollama.py
```

## What to Expect

The demo will run three scenarios:

1. **Simple Branch Creation**
   - AI understands natural language
   - Calls Remote MCP to create branch
   - Shows GitHub operation result

2. **Complex Workflow**
   - Creates branch + file + pull request
   - Demonstrates multi-step operations
   - All via natural language commands

3. **Interactive Mode**
   - Type commands like: "Create a branch called demo"
   - Real-time GitHub operations
   - No limits on requests!

## Performance Notes

**Ollama is slower than cloud APIs:**
- First request: 5-10 seconds (model loading)
- Subsequent requests: 2-5 seconds
- Quality: Good enough for demos, not as good as GPT-4

**Tips for better performance:**
- Keep Ollama running in background
- Use `phi3` for faster responses
- Close other memory-intensive apps

## Troubleshooting

### Ollama Not Running
```bash
# Check if Ollama is running
curl http://localhost:11434

# If not, start it
ollama serve
```

### Model Not Found
```bash
# List installed models
ollama list

# Pull the model if missing
ollama pull llama3.2
```

### Out of Memory
```bash
# Use a smaller model
ollama pull phi3

# Update demo_ollama.py line 34:
# ollama_model="phi3"
```

### Slow Responses
- Normal for first request (model loading)
- Subsequent requests should be faster
- Consider using `phi3` for speed

### GitHub MCP Errors
- Verify your GitHub token has `repo` and `workflow` scopes
- Check repository exists: `ramcysiddique/mcp-demo`
- Ensure SSE client is installed: `pip install sseclient-py`

## Comparison: Ollama vs Cloud APIs

| Feature | Ollama | Gemini | OpenAI |
|---------|--------|--------|--------|
| **Cost** | Free | Free tier | $5 credit |
| **Quotas** | None | 1,500/day | Limited |
| **Speed** | 2-5s | <1s | <1s |
| **Quality** | Good | Excellent | Excellent |
| **Privacy** | Local | Cloud | Cloud |
| **Internet** | Not needed* | Required | Required |

*After initial model download

## Workshop Tips

1. **Pre-download models** before the workshop
2. **Keep Ollama running** in background
3. **Test the demo** 2-3 times beforehand
4. **Have backup**: Keep Gemini setup ready
5. **Show GitHub**: Display actual branches/PRs created

## Switching Between AI Providers

**Use Ollama (free, unlimited):**
```bash
python demo_ollama.py
```

**Use Gemini (free tier, quotas):**
```bash
python demo.py
```

**Use OpenAI (paid):**
```bash
# Edit demo.py to use ai_agent.py
python demo.py
```

## Next Steps

- Try different models: `mistral`, `phi3`, `llama3.2`
- Experiment with natural language commands
- Build your own MCP integrations
- Share your workshop experience!

## Resources

- [Ollama Documentation](https://ollama.ai/docs)
- [Available Models](https://ollama.ai/library)
- [MCP Specification](https://spec.modelcontextprotocol.io/)
- [GitHub API Docs](https://docs.github.com/en/rest)

---

**Ready to go!** 🚀 

1. Start Ollama: `ollama serve`
2. Run demo: `python demo_ollama.py`
3. Enjoy unlimited, free AI-powered GitHub operations!