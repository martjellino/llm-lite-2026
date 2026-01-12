from pydantic import BaseModel, Field
from typing import List, Optional, Literal
from datetime import datetime
from uuid import uuid4


class Message(BaseModel):
    """Represents a single message in a conversation."""

    role: Literal["user", "assistant", "system"]
    content: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class ChatRequest(BaseModel):
    """Request model for chat completion."""

    message: str = Field(..., description="The user's message")
    conversation_id: Optional[str] = Field(None, description="ID of existing conversation to continue")
    model: Optional[str] = Field(None, description="Model to use (e.g., gpt-4, claude-3-opus-20240229)")
    temperature: float = Field(0.7, ge=0.0, le=2.0, description="Sampling temperature")
    max_tokens: Optional[int] = Field(None, description="Maximum tokens to generate")
    stream: bool = Field(True, description="Whether to stream the response")


class ChatResponse(BaseModel):
    """Response model for chat completion."""

    conversation_id: str
    message: str
    model: str
    role: str = "assistant"
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class Conversation(BaseModel):
    """Represents a conversation with message history."""

    id: str = Field(default_factory=lambda: str(uuid4()))
    messages: List[Message] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    model: str = "gpt-3.5-turbo"


class ConversationResponse(BaseModel):
    """Response model for conversation operations."""

    id: str
    message_count: int
    created_at: datetime
    updated_at: datetime
    model: str


class ConversationListResponse(BaseModel):
    """Response model for listing conversations."""

    conversations: List[ConversationResponse]
    total: int


class ModelInfo(BaseModel):
    """Information about an available model."""

    id: str
    provider: str
    description: Optional[str] = None


class ModelsResponse(BaseModel):
    """Response model for available models."""

    models: List[ModelInfo]
    total: int
