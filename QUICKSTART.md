# Quick Start Guide

Get your LLM Lite API up and running in 5 minutes!

## Step 1: Install Dependencies

```bash
# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux/Mac

# Install requirements
pip install -r requirements.txt
```

## Step 2: Configure API Keys

```bash
# Copy example env file
cp .env.example .env
```

Edit `.env` and add at least one API key:

```env
# For OpenAI (recommended for testing)
OPENAI_API_KEY=sk-your-key-here

# OR for Anthropic Claude
ANTHROPIC_API_KEY=sk-ant-your-key-here

# OR for Google Gemini
GEMINI_API_KEY=your-gemini-key-here
```

## Step 3: Start the Server

```bash
python run.py
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

## Step 4: Start Chatting!

### Option A: Use the Web UI (Easiest)

Open your browser and go to:
```
http://localhost:8000
```

You'll see a chat interface where you can:
- Select a model from the dropdown
- Type a message and press Enter
- See responses stream in real-time

### Option B: Use the Example Client

Open a new terminal and run:
```bash
python example_client.py
```

### Option C: Test with curl

```bash
curl http://localhost:8000/health
```

## Step 5: Explore More

Visit the interactive documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Common Commands

```bash
# Start server
python run.py

# Test with example client
python example_client.py

# Health check
curl http://localhost:8000/health

# List models
curl http://localhost:8000/models

# Simple chat
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "Hello!", "stream": false}'
```

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Explore different models and parameters
- Build your own client application
- Integrate with your frontend

## Troubleshooting

**Server won't start:**
- Check if port 8000 is available
- Verify virtual environment is activated
- Ensure all dependencies are installed

**API errors:**
- Verify your API key is correct in `.env`
- Check that you have credits/quota with your LLM provider
- Look at server logs for detailed error messages

**Import errors:**
- Reinstall dependencies: `pip install -r requirements.txt`
- Make sure you're in the project directory
