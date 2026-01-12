# LLM Lite API

A lightweight FastAPI application for LLM interactions with conversation management, built using LiteLLM for unified access to multiple LLM providers.

## Features

- **Web UI**: Modern, responsive chat interface built-in (access at http://localhost:8000)
- **Multiple LLM Provider Support**: Use OpenAI, Anthropic Claude, Google Gemini, Cohere, and more through a unified API
- **Streaming Responses**: Real-time streaming of LLM responses for better UX
- **Conversation History**: Maintain and manage conversation context across multiple messages
- **Model Selection**: Choose from different models on a per-request basis
- **RESTful API**: Clean, well-documented REST endpoints
- **CORS Enabled**: Ready for frontend integration

## Prerequisites

- Python 3.8+
- API keys for your chosen LLM provider(s)

## Installation

1. Clone or navigate to the project directory:
```bash
cd llt-lite
```

2. Create a virtual environment:
```bash
python -m venv venv
```

3. Activate the virtual environment:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Set up environment variables:
```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your API keys
```

## Configuration

Edit the `.env` file and add your API keys:

```env
# For OpenAI
OPENAI_API_KEY=sk-your-key-here

# For Anthropic Claude
ANTHROPIC_API_KEY=sk-ant-your-key-here

# For Google Gemini
GEMINI_API_KEY=your-gemini-key-here

# For Cohere
COHERE_API_KEY=your-cohere-key-here

# App settings
DEFAULT_MODEL=gpt-3.5-turbo
PORT=8000
DEBUG=True
```

### Getting API Keys

- **OpenAI**: Get your API key at https://platform.openai.com/api-keys
- **Anthropic Claude**: Get your API key at https://console.anthropic.com/
- **Google Gemini**: Get your API key at https://aistudio.google.com/app/apikey
- **Cohere**: Get your API key at https://dashboard.cohere.com/api-keys

## Running the Application

Start the server:

```bash
python run.py
```

The API will be available at `http://localhost:8000`

### Access the Web UI

Open your browser and go to:
```
http://localhost:8000
```

You'll see a modern chat interface where you can:
- Select different AI models (GPT, Gemini, Claude, etc.)
- Have conversations with streaming responses
- Manage conversation history
- Adjust temperature and other settings

For more details, see [FRONTEND.md](FRONTEND.md)

### API Documentation

Interactive API docs are also available at:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## API Endpoints

### Health Check
```bash
GET /health
```

### List Available Models
```bash
GET /models
```

### Chat Completion (Streaming)
```bash
POST /chat
Content-Type: application/json

{
  "message": "Hello! How are you?",
  "conversation_id": "optional-existing-id",
  "model": "gpt-3.5-turbo",
  "temperature": 0.7,
  "stream": true
}
```

### List Conversations
```bash
GET /conversations
```

### Get Specific Conversation
```bash
GET /conversations/{conversation_id}
```

### Create New Conversation
```bash
POST /conversations?model=gpt-4
```

### Delete Conversation
```bash
DELETE /conversations/{conversation_id}
```

## Usage Examples

### Example 1: Simple Chat (Streaming)

```python
import requests
import json

url = "http://localhost:8000/chat"
data = {
    "message": "What is the capital of France?",
    "stream": True
}

response = requests.post(url, json=data, stream=True)

for line in response.iter_lines():
    if line:
        decoded_line = line.decode('utf-8')
        if decoded_line.startswith('data: '):
            json_data = json.loads(decoded_line[6:])
            if 'chunk' in json_data:
                print(json_data['chunk'], end='', flush=True)
            elif 'done' in json_data:
                print(f"\nConversation ID: {json_data['conversation_id']}")
```

### Example 2: Continue Conversation

```python
import requests

url = "http://localhost:8000/chat"

# First message
response1 = requests.post(url, json={
    "message": "My name is Alice",
    "stream": False
})
data1 = response1.json()
conversation_id = data1['conversation_id']

# Continue conversation
response2 = requests.post(url, json={
    "message": "What's my name?",
    "conversation_id": conversation_id,
    "stream": False
})
data2 = response2.json()
print(data2['message'])  # Should remember the name is Alice
```

### Example 3: Using Different Models

```python
import requests

# Use GPT-4
response = requests.post("http://localhost:8000/chat", json={
    "message": "Explain quantum computing",
    "model": "gpt-4",
    "stream": False
})

# Use Claude
response = requests.post("http://localhost:8000/chat", json={
    "message": "Explain quantum computing",
    "model": "claude-3-opus-20240229",
    "stream": False
})

# Use Google Gemini
response = requests.post("http://localhost:8000/chat", json={
    "message": "Explain quantum computing",
    "model": "gemini-1.5-pro",
    "stream": False
})
```

### Example 4: Using curl

```bash
# Simple chat
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Tell me a joke",
    "stream": false
  }'

# List conversations
curl "http://localhost:8000/conversations"

# Get available models
curl "http://localhost:8000/models"
```

### Example 5: Python Client Class

```python
import requests
import json
from typing import Optional, Generator

class LLMLiteClient:
    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url

    def chat(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        model: Optional[str] = None,
        stream: bool = True
    ) -> Generator[str, None, None] if stream else str:
        url = f"{self.base_url}/chat"
        data = {
            "message": message,
            "stream": stream
        }
        if conversation_id:
            data["conversation_id"] = conversation_id
        if model:
            data["model"] = model

        response = requests.post(url, json=data, stream=stream)

        if stream:
            return self._handle_stream(response)
        else:
            return response.json()

    def _handle_stream(self, response):
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                if decoded_line.startswith('data: '):
                    json_data = json.loads(decoded_line[6:])
                    if 'chunk' in json_data:
                        yield json_data['chunk']

    def list_conversations(self):
        url = f"{self.base_url}/conversations"
        return requests.get(url).json()

    def get_conversation(self, conversation_id: str):
        url = f"{self.base_url}/conversations/{conversation_id}"
        return requests.get(url).json()

    def delete_conversation(self, conversation_id: str):
        url = f"{self.base_url}/conversations/{conversation_id}"
        return requests.delete(url).json()

# Usage
client = LLMLiteClient()

# Streaming chat
for chunk in client.chat("Hello!", stream=True):
    print(chunk, end='', flush=True)

# Non-streaming chat
response = client.chat("Tell me a fact", stream=False)
print(response['message'])
```

## Project Structure

```
llt-lite/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application and routes
│   ├── config.py            # Configuration management
│   ├── models.py            # Pydantic models
│   ├── llm_service.py       # LiteLLM integration
│   ├── conversation_store.py # Conversation history management
│   └── exceptions.py        # Error handlers
├── frontend/
│   ├── index.html           # Web UI interface
│   ├── style.css            # UI styling
│   └── app.js               # Frontend JavaScript
├── .env.example             # Example environment variables
├── .gitignore
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
├── example_client.py        # Python client examples
├── README.md                # Main documentation
├── FRONTEND.md              # Frontend documentation
├── QUICKSTART.md            # Quick setup guide
└── GEMINI_SETUP.md          # Google Gemini setup guide
```

## Supported Models

The application supports various models through LiteLLM:

**OpenAI:**
- gpt-4
- gpt-4-turbo
- gpt-3.5-turbo

**Anthropic:**
- claude-3-opus-20240229
- claude-3-sonnet-20240229
- claude-3-haiku-20240307

**Google Gemini:**
- gemini-1.5-pro
- gemini-1.5-flash
- gemini-pro

**Cohere:**
- command-r-plus
- command-r

And many more! Check `/models` endpoint for a full list.

## Development

To run in development mode with auto-reload:

```bash
python run.py
```

The server will automatically reload when you make changes to the code.

## Notes

- Conversation history is stored in-memory and will be lost on server restart
- For production use, consider implementing persistent storage (database)
- API keys should be kept secure and never committed to version control
- Rate limits and costs depend on your chosen LLM provider

## Troubleshooting

**Import Error for litellm:**
```bash
pip install --upgrade litellm
```

**API Key Issues:**
Make sure your `.env` file is properly configured with valid API keys.

**Port Already in Use:**
Change the PORT in your `.env` file or specify a different port.

## License

MIT License
