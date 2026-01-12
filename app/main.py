from fastapi import FastAPI, HTTPException
from fastapi.responses import StreamingResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from datetime import datetime
from typing import Optional
import json
import os

from app.config import settings
from app.models import (
    ChatRequest,
    ChatResponse,
    ConversationResponse,
    ConversationListResponse,
    ModelsResponse,
    ModelInfo,
    Message,
)
from app.llm_service import llm_service
from app.conversation_store import conversation_store
from app.exceptions import (
    http_exception_handler,
    validation_exception_handler,
    generic_exception_handler,
)


app = FastAPI(
    title="LLM Lite API",
    description="A lightweight FastAPI application for LLM interactions with conversation management",
    version="1.0.0",
)

# Add exception handlers
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
app.add_exception_handler(Exception, generic_exception_handler)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for frontend
frontend_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend")
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")


@app.get("/")
async def root():
    """Serve the frontend or return API information."""
    # If frontend exists, serve the index.html
    frontend_index = os.path.join(os.path.dirname(os.path.dirname(__file__)), "frontend", "index.html")
    if os.path.exists(frontend_index):
        return FileResponse(frontend_index)

    # Otherwise return API information
    return {
        "name": "LLM Lite API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "health": "/health",
            "chat": "/chat",
            "models": "/models",
            "conversations": "/conversations",
        },
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "timestamp": datetime.utcnow().isoformat()}


@app.get("/models", response_model=ModelsResponse)
async def list_models():
    """List available LLM models."""
    models = llm_service.get_available_models()
    return ModelsResponse(
        models=[ModelInfo(**model) for model in models],
        total=len(models),
    )


@app.post("/chat")
async def chat(request: ChatRequest):
    """
    Chat completion endpoint with streaming support.

    Supports both new conversations and continuing existing ones.
    """
    # Determine model to use
    model = request.model or settings.default_model

    # Get or create conversation
    if request.conversation_id:
        conversation = conversation_store.get_conversation(request.conversation_id)
        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")
    else:
        conversation = conversation_store.create_conversation(model=model)

    # Add user message to conversation
    user_message = Message(role="user", content=request.message)
    conversation_store.add_message(conversation.id, user_message)

    # Get conversation history
    messages = conversation_store.get_messages(conversation.id)

    if request.stream:
        # Streaming response
        async def generate():
            full_response = ""
            try:
                async for chunk in llm_service.chat_completion_stream(
                    messages=messages,
                    model=model,
                    temperature=request.temperature,
                    max_tokens=request.max_tokens,
                ):
                    full_response += chunk
                    # Send as Server-Sent Events format
                    yield f"data: {json.dumps({'chunk': chunk})}\n\n"

                # Add assistant message to conversation
                assistant_message = Message(role="assistant", content=full_response)
                conversation_store.add_message(conversation.id, assistant_message)

                # Send final message with conversation ID
                final_data = {
                    "conversation_id": conversation.id,
                    "model": model,
                    "done": True,
                }
                yield f"data: {json.dumps(final_data)}\n\n"

            except Exception as e:
                error_data = {"error": str(e)}
                yield f"data: {json.dumps(error_data)}\n\n"

        return StreamingResponse(generate(), media_type="text/event-stream")

    else:
        # Non-streaming response
        try:
            response_text = await llm_service.chat_completion(
                messages=messages,
                model=model,
                temperature=request.temperature,
                max_tokens=request.max_tokens,
            )

            # Add assistant message to conversation
            assistant_message = Message(role="assistant", content=response_text)
            conversation_store.add_message(conversation.id, assistant_message)

            return ChatResponse(
                conversation_id=conversation.id,
                message=response_text,
                model=model,
                role="assistant",
            )

        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


@app.get("/conversations", response_model=ConversationListResponse)
async def list_conversations():
    """List all conversations."""
    conversations = conversation_store.list_conversations()
    conversation_responses = [
        ConversationResponse(
            id=conv.id,
            message_count=len(conv.messages),
            created_at=conv.created_at,
            updated_at=conv.updated_at,
            model=conv.model,
        )
        for conv in conversations
    ]
    return ConversationListResponse(
        conversations=conversation_responses,
        total=len(conversation_responses),
    )


@app.get("/conversations/{conversation_id}")
async def get_conversation(conversation_id: str):
    """Get a specific conversation with all messages."""
    conversation = conversation_store.get_conversation(conversation_id)
    if not conversation:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return conversation


@app.delete("/conversations/{conversation_id}")
async def delete_conversation(conversation_id: str):
    """Delete a conversation."""
    success = conversation_store.delete_conversation(conversation_id)
    if not success:
        raise HTTPException(status_code=404, detail="Conversation not found")
    return {"message": "Conversation deleted successfully", "conversation_id": conversation_id}


@app.post("/conversations")
async def create_conversation(model: Optional[str] = None):
    """Create a new conversation."""
    conversation = conversation_store.create_conversation(model=model or settings.default_model)
    return ConversationResponse(
        id=conversation.id,
        message_count=0,
        created_at=conversation.created_at,
        updated_at=conversation.updated_at,
        model=conversation.model,
    )
