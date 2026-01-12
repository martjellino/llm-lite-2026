# LLM Lite - Application Summary

## Overview

**LLM Lite** is a lightweight chat application that provides a unified interface to interact with multiple Large Language Model (LLM) providers through a single API. It features both a REST API and a modern web-based chat interface.

## Key Features

### 🌐 Multi-Provider Support
- **OpenAI** (GPT-3.5, GPT-4, GPT-4 Turbo)
- **Google Gemini** (2.5 Flash, 2.0 Flash, Flash Latest, Pro Latest)
- **Anthropic Claude** (Haiku, Sonnet, Opus)
- **Cohere** (Command-R, Command-R+)

### 💬 Chat Capabilities
- **Streaming Responses** - Real-time token-by-token streaming
- **Conversation History** - Maintains context across multiple messages
- **Model Switching** - Change models mid-conversation
- **Temperature Control** - Adjust response creativity
- **Web UI** - Modern, responsive chat interface

### 🔧 Developer Features
- **RESTful API** - Clean, well-documented endpoints
- **CORS Enabled** - Ready for frontend integration
- **Swagger/ReDoc** - Auto-generated API documentation
- **Simple Configuration** - Environment variable based setup

## Architecture

### Technology Stack

**Backend:**
- **FastAPI** - Modern Python web framework
- **LiteLLM** - Unified LLM provider interface
- **Uvicorn** - ASGI server
- **Pydantic** - Data validation

**Frontend:**
- **Vanilla JavaScript** - No framework dependencies
- **Server-Sent Events (SSE)** - For streaming responses
- **Modern CSS** - Responsive design

### Project Structure

```
llt-lite/
├── app/                          # Backend application
│   ├── main.py                   # FastAPI routes & application
│   ├── llm_service.py            # LiteLLM integration wrapper
│   ├── conversation_store.py     # In-memory conversation management
│   ├── models.py                 # Pydantic data models
│   ├── config.py                 # Settings & environment variables
│   └── exceptions.py             # Error handling
├── frontend/                     # Web UI
│   ├── index.html                # Chat interface
│   ├── style.css                 # Styling
│   └── app.js                    # Frontend logic
├── .env                          # Configuration (API keys)
├── requirements.txt              # Python dependencies
└── run.py                        # Application entry point
```

## How It Works

### 1. Request Flow

```
User → Frontend UI → POST /chat → FastAPI → LiteLLM → LLM Provider → Response
                                      ↓
                                Conversation Store
```

### 2. Key Components

**LLM Service (`app/llm_service.py`)**
- Wraps LiteLLM for unified LLM access
- Handles both streaming and non-streaming completions
- Manages model selection and parameters

**Conversation Store (`app/conversation_store.py`)**
- In-memory storage of conversation history
- UUID-based conversation tracking
- Message history management

**API Routes (`app/main.py`)**
- `/chat` - Chat completion (streaming/non-streaming)
- `/conversations` - Conversation management
- `/models` - List available models
- `/health` - Health check

**Frontend (`frontend/`)**
- Real-time chat interface
- Conversation history sidebar
- Model selection dropdown
- Temperature slider
- Streaming response rendering

### 3. Conversation Management

Each conversation:
- Has a unique UUID
- Stores all messages (user + assistant)
- Maintains conversation context
- Tracks creation/update timestamps
- Associates with a specific model

### 4. Streaming Implementation

**Backend:**
- Uses FastAPI's `StreamingResponse`
- Yields chunks via Server-Sent Events (SSE)
- Format: `data: {"chunk": "text"}\n\n`

**Frontend:**
- Listens to SSE stream
- Updates UI in real-time
- Handles connection errors gracefully

## Current Configuration

### Default Settings
- **Port:** 8000
- **Host:** 0.0.0.0 (all interfaces)
- **Default Model:** `gemini/gemini-2.5-flash`
- **Debug Mode:** Enabled

### API Keys Required
Set in `.env` file:
```env
GEMINI_API_KEY=your_key_here
OPENAI_API_KEY=your_key_here
ANTHROPIC_API_KEY=your_key_here
COHERE_API_KEY=your_key_here
```

### Available Models (Configured)

**Google Gemini:**
- `gemini/gemini-2.5-flash` (Default, Recommended)
- `gemini/gemini-flash-latest`
- `gemini/gemini-pro-latest`
- `gemini/gemini-2.0-flash`
- `gemini/gemini-2.0-flash-exp`

**OpenAI:**
- `gpt-3.5-turbo`
- `gpt-4`
- `gpt-4-turbo`

**Anthropic:**
- `claude-3-haiku-20240307`
- `claude-3-sonnet-20240229`
- `claude-3-opus-20240229`

**Cohere:**
- `command-r`
- `command-r-plus`

## API Endpoints

### Chat Completion
```http
POST /chat
Content-Type: application/json

{
  "message": "Your message here",
  "conversation_id": "optional-uuid",
  "model": "gemini/gemini-2.5-flash",
  "temperature": 0.7,
  "stream": true
}
```

### List Conversations
```http
GET /conversations
```

### Get Conversation
```http
GET /conversations/{conversation_id}
```

### Delete Conversation
```http
DELETE /conversations/{conversation_id}
```

### List Models
```http
GET /models
```

### Health Check
```http
GET /health
```

## Usage Examples

### Basic Chat (curl)
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello!",
    "model": "gemini/gemini-2.5-flash",
    "stream": false
  }'
```

### Python Client
```python
import requests

response = requests.post("http://localhost:8000/chat", json={
    "message": "Explain quantum computing",
    "model": "gemini/gemini-2.5-flash",
    "stream": False
})

print(response.json()["message"])
```

### Web Interface
Simply open `http://localhost:8000` in your browser.

## Data Flow Example

```
1. User sends message "Hello" via frontend
   ↓
2. Frontend POST /chat with message
   ↓
3. FastAPI creates/retrieves conversation
   ↓
4. Adds user message to conversation store
   ↓
5. LLM Service calls LiteLLM with conversation history
   ↓
6. LiteLLM routes to appropriate provider (e.g., Google Gemini)
   ↓
7. Provider returns response (streaming or complete)
   ↓
8. Response stored in conversation
   ↓
9. Sent back to frontend (SSE stream or JSON)
   ↓
10. Frontend displays response to user
```

## Storage

**Current Implementation:**
- **In-Memory** - Conversations stored in Python dictionary
- Lost on server restart
- Fast, simple, suitable for development

**Production Considerations:**
- Replace with database (PostgreSQL, MongoDB, Redis)
- Add persistence layer
- Implement user authentication
- Add conversation search/filtering

## Security Notes

- API keys stored in `.env` (not in git)
- CORS enabled for all origins (development only)
- No authentication (add for production)
- No rate limiting (add for production)
- No input sanitization beyond Pydantic validation

## Performance Characteristics

- **Latency:** Depends on LLM provider
- **Throughput:** Limited by provider rate limits
- **Memory:** Scales with number of conversations
- **Concurrent Requests:** Handled by FastAPI/Uvicorn

## Recent Updates

### January 2026 - Gemini Model Fix
- Updated to Gemini 2.x models (1.5 deprecated)
- New default: `gemini/gemini-2.5-flash`
- Added support for latest Gemini models
- Updated frontend dropdown options

## Dependencies

```
fastapi==0.115.0          # Web framework
uvicorn==0.32.0           # ASGI server
litellm==1.52.0           # LLM provider abstraction
pydantic==2.10.0          # Data validation
pydantic-settings==2.6.0  # Settings management
python-dotenv==1.0.1      # Environment variables
google-generativeai>=0.3.0 # Gemini support
```

## Running the Application

```bash
# Install dependencies
pip install -r requirements.txt

# Configure API keys in .env
cp .env.example .env
# Edit .env with your keys

# Start server
python run.py

# Access web UI
open http://localhost:8000

# View API docs
open http://localhost:8000/docs
```

## Limitations

1. **No Persistence** - Conversations lost on restart
2. **No Authentication** - Open to anyone
3. **No Rate Limiting** - Can be abused
4. **Single Server** - No load balancing
5. **In-Memory Storage** - Limited by RAM
6. **No User Management** - All conversations global
7. **No Message Editing** - Cannot edit sent messages
8. **No Conversation Export** - Cannot download history

## Future Enhancements (Suggestions)

- Database integration (PostgreSQL/MongoDB)
- User authentication and authorization
- Conversation search and filtering
- Message editing and regeneration
- Export conversations (JSON, Markdown)
- File uploads (images, documents)
- Custom system prompts
- Token usage tracking and limits
- Multiple conversation threads
- Conversation sharing

## Status

✅ **Fully Functional** - Ready for development and testing
⚠️ **Not Production Ready** - Requires authentication, persistence, and security hardening

## Summary

LLM Lite is a clean, simple, and extensible foundation for building LLM-powered chat applications. It provides a unified interface to multiple LLM providers with both API and web interfaces, making it ideal for prototyping, learning, and development.
