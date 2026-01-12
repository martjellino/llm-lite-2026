# LLM Lite - Usage Guide

This guide will walk you through using the LLM Lite application, both the Web UI and the API.

## Getting Started (5 Minutes)

### Step 1: Configure Your API Key

1. Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

2. Edit `.env` and add at least one API key:
```env
# For Google Gemini (Free tier available!)
GEMINI_API_KEY=your-key-here

# OR for OpenAI
OPENAI_API_KEY=sk-your-key-here
```

Get your keys:
- **Google Gemini**: https://aistudio.google.com/app/apikey (Free!)
- **OpenAI**: https://platform.openai.com/api-keys
- **Anthropic**: https://console.anthropic.com/

### Step 2: Start the Server

```bash
python run.py
```

### Step 3: Open the Web UI

Go to: **http://localhost:8000**

## Using the Web Interface

### Main Components

```
┌─────────────────────────────────────────────────────────┐
│  Sidebar          │  Main Chat Area                     │
│                   │                                      │
│  💬 LLM Lite     │  ┌──────────────────────────────┐  │
│                   │  │  Chat Header                 │  │
│  ➕ New Chat     │  │  Conversation Title          │  │
│                   │  └──────────────────────────────┘  │
│  Model: Gemini    │                                      │
│  ┌──────────┐    │  ┌──────────────────────────────┐  │
│  │ Dropdown │    │  │  👤 User Message             │  │
│  └──────────┘    │  │  Hello! How are you?         │  │
│                   │  └──────────────────────────────┘  │
│  Temperature: 0.7 │                                      │
│  ━━━━━━━━━━━━━    │  ┌──────────────────────────────┐  │
│                   │  │  🤖 Assistant Response       │  │
│  ☑ Stream        │  │  I'm doing great! How can I  │  │
│                   │  │  help you today?             │  │
│  Recent Chats     │  └──────────────────────────────┘  │
│  ┌──────────┐    │                                      │
│  │ Chat 1   │    │  ┌──────────────────────────────┐  │
│  │ Chat 2   │    │  │  Type your message...        │  │
│  └──────────┘    │  │  [Send ➤]                    │  │
│                   │  └──────────────────────────────┘  │
└─────────────────────────────────────────────────────────┘
```

### Quick Start Chat

1. **Select a Model**: Choose from the dropdown (e.g., "Gemini 1.5 Flash")
2. **Type Your Message**: In the input box at the bottom
3. **Send**: Press Enter or click the ➤ button
4. **Watch the Response**: It will stream in real-time!

### Example Conversations

#### Example 1: Simple Question

```
You: What is Python?

🤖 Assistant: Python is a high-level, interpreted programming
language known for its simplicity and readability. It's widely
used for web development, data science, automation, and more...
```

#### Example 2: Creative Writing

```
You: Write a haiku about coding

🤖 Assistant:
Code flows through the night,
Debugging until dawn breaks,
Coffee fuels the fight.
```

#### Example 3: Continuing a Conversation

```
You: My favorite color is blue

🤖 Assistant: That's a great choice! Blue is often associated
with calmness and tranquility. Do you have a favorite shade?

You: What's my favorite color?

🤖 Assistant: Your favorite color is blue! You just mentioned
that in our conversation.
```

## Web UI Features

### 1. Model Selection

Choose from multiple AI providers:

- **Google Gemini** (gemini-1.5-flash) - Fast & Free
- **OpenAI** (gpt-3.5-turbo, gpt-4) - Most popular
- **Anthropic** (claude-3-haiku, sonnet, opus) - High quality
- **Cohere** (command-r) - Great for summaries

### 2. Temperature Control

Adjust creativity vs consistency:

- **0.0-0.3**: Factual, consistent answers
- **0.4-0.7**: Balanced (default: 0.7)
- **0.8-2.0**: Creative, varied responses

### 3. Streaming

- **Enabled**: See responses as they're typed (recommended)
- **Disabled**: Wait for complete response

### 4. Conversation Management

- **New Chat**: Start fresh conversation
- **Recent Chats**: View and reload past conversations
- **Delete**: Remove conversations you don't need

## Using the Python API

### Simple Request

```python
import requests

response = requests.post("http://localhost:8000/chat", json={
    "message": "Hello!",
    "model": "gemini-1.5-flash",
    "stream": False
})

print(response.json()['message'])
```

### Streaming Response

```python
import requests
import json

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "message": "Tell me a story",
        "model": "gemini-1.5-flash",
        "stream": True
    },
    stream=True
)

for line in response.iter_lines():
    if line:
        data = json.loads(line.decode('utf-8')[6:])
        if 'chunk' in data:
            print(data['chunk'], end='', flush=True)
```

### Continue Conversation

```python
# First message
response1 = requests.post("http://localhost:8000/chat", json={
    "message": "My name is Alice",
    "stream": False
})
conv_id = response1.json()['conversation_id']

# Continue conversation
response2 = requests.post("http://localhost:8000/chat", json={
    "message": "What's my name?",
    "conversation_id": conv_id,
    "stream": False
})
print(response2.json()['message'])  # Will say "Alice"
```

## Tips & Best Practices

### Choosing the Right Model

**For quick questions**: Use Gemini 1.5 Flash or GPT-3.5 Turbo
- Fast responses
- Cost-effective
- Good for most tasks

**For complex tasks**: Use GPT-4 or Claude 3 Opus
- Better reasoning
- More accurate
- Worth the extra cost

**For long documents**: Use Gemini 1.5 Pro
- 2M token context window
- Can process entire books

### Temperature Settings

**Factual Tasks** (temp: 0.0-0.3):
- Math problems
- Code generation
- Data extraction

**General Chat** (temp: 0.5-0.9):
- Q&A
- Explanations
- Conversations

**Creative Tasks** (temp: 1.0-2.0):
- Story writing
- Brainstorming
- Poetry

### Performance Tips

1. **Enable Streaming**: Better UX for long responses
2. **Use Faster Models**: Gemini Flash or GPT-3.5 for speed
3. **Lower Temperature**: Faster, more predictable
4. **Clear Old Chats**: Delete conversations you don't need

## Common Use Cases

### 1. Learning & Education

```
You: Explain quantum entanglement in simple terms

Model: Gemini 1.5 Flash
Temperature: 0.5
```

### 2. Code Help

```
You: Write a Python function to check if a number is prime

Model: GPT-4 or Claude 3
Temperature: 0.2
```

### 3. Creative Writing

```
You: Write a short sci-fi story about time travel

Model: Claude 3 Opus or GPT-4
Temperature: 1.0
```

### 4. Brainstorming

```
You: Give me 10 unique business ideas for 2026

Model: Any model
Temperature: 0.9
```

### 5. Data Analysis

```
You: Analyze this data and find patterns: [paste data]

Model: GPT-4 or Gemini 1.5 Pro
Temperature: 0.3
```

## Troubleshooting

### Problem: "API Connection Failed"

**Solution**:
1. Check if server is running: `python run.py`
2. Visit http://localhost:8000/health
3. Check firewall settings

### Problem: "Invalid API Key"

**Solution**:
1. Verify key in `.env` file
2. Remove any extra spaces
3. Restart the server
4. Check key is valid at provider's website

### Problem: "Model Not Available"

**Solution**:
1. Make sure you have the right API key
2. Check model name is correct
3. Try a different model

### Problem: "Slow Responses"

**Solution**:
1. Use a faster model (Gemini Flash, GPT-3.5)
2. Lower temperature
3. Enable streaming
4. Check your internet connection

## Keyboard Shortcuts

- **Enter**: Send message
- **Shift + Enter**: New line in message
- **Escape**: Cancel current request (future feature)

## API Endpoints Summary

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/` | GET | Web UI or API info |
| `/health` | GET | Check API status |
| `/models` | GET | List available models |
| `/chat` | POST | Send chat message |
| `/conversations` | GET | List conversations |
| `/conversations/{id}` | GET | Get specific conversation |
| `/conversations/{id}` | DELETE | Delete conversation |

## Next Steps

1. Try different models and compare responses
2. Experiment with temperature settings
3. Build your own client using the API
4. Integrate into your applications
5. Read FRONTEND.md for UI customization
6. Check GEMINI_SETUP.md for Gemini details

## Getting Help

- **Documentation**: See README.md, FRONTEND.md
- **API Docs**: http://localhost:8000/docs
- **Examples**: See example_client.py
- **Issues**: Check browser console (F12) for errors

Enjoy chatting with AI! 🚀
