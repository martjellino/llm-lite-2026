from typing import Dict, List, Optional
from datetime import datetime
from uuid import uuid4
from app.models import Conversation, Message


class ConversationStore:
    """In-memory store for conversation history."""

    def __init__(self):
        self._conversations: Dict[str, Conversation] = {}

    def create_conversation(self, model: str = "gpt-3.5-turbo") -> Conversation:
        """Create a new conversation."""
        conversation = Conversation(
            id=str(uuid4()),
            model=model,
            messages=[],
            created_at=datetime.utcnow(),
            updated_at=datetime.utcnow()
        )
        self._conversations[conversation.id] = conversation
        return conversation

    def get_conversation(self, conversation_id: str) -> Optional[Conversation]:
        """Retrieve a conversation by ID."""
        return self._conversations.get(conversation_id)

    def list_conversations(self) -> List[Conversation]:
        """List all conversations sorted by most recent first."""
        return sorted(
            self._conversations.values(),
            key=lambda c: c.updated_at,
            reverse=True
        )

    def add_message(self, conversation_id: str, message: Message) -> bool:
        """Add a message to a conversation."""
        conversation = self._conversations.get(conversation_id)
        if not conversation:
            return False

        conversation.messages.append(message)
        conversation.updated_at = datetime.utcnow()
        return True

    def delete_conversation(self, conversation_id: str) -> bool:
        """Delete a conversation."""
        if conversation_id in self._conversations:
            del self._conversations[conversation_id]
            return True
        return False

    def get_messages(self, conversation_id: str) -> Optional[List[Message]]:
        """Get all messages from a conversation."""
        conversation = self._conversations.get(conversation_id)
        return conversation.messages if conversation else None

    def clear_all(self):
        """Clear all conversations (useful for testing)."""
        self._conversations.clear()


# Global conversation store instance
conversation_store = ConversationStore()
