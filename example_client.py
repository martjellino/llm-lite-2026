"""
Example client for testing the LLM Lite API.

Run this after starting the server with: python run.py
"""

import requests
import json
from typing import Optional


class LLMLiteClient:
    """Simple client for interacting with LLM Lite API."""

    def __init__(self, base_url: str = "http://localhost:8000"):
        self.base_url = base_url
        self.session = requests.Session()

    def health_check(self):
        """Check if the API is running."""
        response = self.session.get(f"{self.base_url}/health")
        return response.json()

    def list_models(self):
        """Get available models."""
        response = self.session.get(f"{self.base_url}/models")
        return response.json()

    def chat_stream(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = 0.7
    ):
        """Send a chat message and stream the response."""
        data = {
            "message": message,
            "stream": True,
            "temperature": temperature
        }
        if conversation_id:
            data["conversation_id"] = conversation_id
        if model:
            data["model"] = model

        response = self.session.post(
            f"{self.base_url}/chat",
            json=data,
            stream=True
        )

        full_response = ""
        conv_id = None

        print("Assistant: ", end="", flush=True)
        for line in response.iter_lines():
            if line:
                decoded_line = line.decode('utf-8')
                if decoded_line.startswith('data: '):
                    json_data = json.loads(decoded_line[6:])

                    if 'chunk' in json_data:
                        chunk = json_data['chunk']
                        print(chunk, end='', flush=True)
                        full_response += chunk

                    elif 'conversation_id' in json_data:
                        conv_id = json_data['conversation_id']

        print()  # New line after streaming
        return full_response, conv_id

    def chat(
        self,
        message: str,
        conversation_id: Optional[str] = None,
        model: Optional[str] = None,
        temperature: float = 0.7
    ):
        """Send a chat message and get the complete response."""
        data = {
            "message": message,
            "stream": False,
            "temperature": temperature
        }
        if conversation_id:
            data["conversation_id"] = conversation_id
        if model:
            data["model"] = model

        response = self.session.post(f"{self.base_url}/chat", json=data)
        return response.json()

    def list_conversations(self):
        """List all conversations."""
        response = self.session.get(f"{self.base_url}/conversations")
        return response.json()

    def get_conversation(self, conversation_id: str):
        """Get a specific conversation."""
        response = self.session.get(f"{self.base_url}/conversations/{conversation_id}")
        return response.json()

    def delete_conversation(self, conversation_id: str):
        """Delete a conversation."""
        response = self.session.delete(f"{self.base_url}/conversations/{conversation_id}")
        return response.json()


def example_1_simple_chat():
    """Example 1: Simple chat without conversation history."""
    print("\n=== Example 1: Simple Chat ===\n")
    client = LLMLiteClient()

    # Check health
    health = client.health_check()
    print(f"API Status: {health['status']}\n")

    # Simple chat
    print("User: What is Python?")
    response, conv_id = client.chat_stream("What is Python?")
    print(f"\nConversation ID: {conv_id}\n")


def example_2_conversation_history():
    """Example 2: Multi-turn conversation with history."""
    print("\n=== Example 2: Conversation with History ===\n")
    client = LLMLiteClient()

    # First message
    print("User: My favorite color is blue")
    _, conv_id = client.chat_stream("My favorite color is blue")

    # Second message - should remember the color
    print("\nUser: What's my favorite color?")
    client.chat_stream("What's my favorite color?", conversation_id=conv_id)

    # Get conversation history
    print("\n--- Full Conversation History ---")
    conversation = client.get_conversation(conv_id)
    for msg in conversation['messages']:
        print(f"{msg['role'].upper()}: {msg['content']}")


def example_3_different_models():
    """Example 3: Using different models."""
    print("\n=== Example 3: Different Models ===\n")
    client = LLMLiteClient()

    # List available models
    models = client.list_models()
    print(f"Available models: {models['total']} models")
    for model in models['models'][:3]:
        print(f"  - {model['id']} ({model['provider']})")

    # Use specific model (if you have API key configured)
    print("\nUsing specific model:")
    print("User: Tell me a short joke")
    client.chat_stream("Tell me a short joke", model="gpt-3.5-turbo")


def example_4_non_streaming():
    """Example 4: Non-streaming response."""
    print("\n=== Example 4: Non-Streaming Response ===\n")
    client = LLMLiteClient()

    print("User: What is 2+2?")
    response = client.chat("What is 2+2?")
    print(f"Assistant: {response['message']}")
    print(f"Model used: {response['model']}")


def example_5_manage_conversations():
    """Example 5: Managing conversations."""
    print("\n=== Example 5: Managing Conversations ===\n")
    client = LLMLiteClient()

    # Create multiple conversations
    print("Creating conversations...")
    _, conv_id_1 = client.chat_stream("Hello!")
    _, conv_id_2 = client.chat_stream("Hi there!")

    # List conversations
    conversations = client.list_conversations()
    print(f"\nTotal conversations: {conversations['total']}")
    for conv in conversations['conversations']:
        print(f"  - ID: {conv['id'][:8]}... | Messages: {conv['message_count']} | Model: {conv['model']}")

    # Delete a conversation
    print(f"\nDeleting conversation {conv_id_1[:8]}...")
    client.delete_conversation(conv_id_1)

    # List again
    conversations = client.list_conversations()
    print(f"Remaining conversations: {conversations['total']}")


def interactive_mode():
    """Interactive chat mode."""
    print("\n=== Interactive Chat Mode ===")
    print("Type 'exit' to quit, 'new' to start new conversation\n")

    client = LLMLiteClient()
    conversation_id = None

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() == 'exit':
                print("Goodbye!")
                break

            if user_input.lower() == 'new':
                conversation_id = None
                print("Started new conversation\n")
                continue

            if not user_input:
                continue

            _, conversation_id = client.chat_stream(
                user_input,
                conversation_id=conversation_id
            )
            print()

        except KeyboardInterrupt:
            print("\nGoodbye!")
            break
        except Exception as e:
            print(f"Error: {e}\n")


def main():
    """Run all examples."""
    print("=" * 60)
    print("LLM Lite API - Example Client")
    print("=" * 60)

    try:
        # Run examples
        example_1_simple_chat()
        input("\nPress Enter to continue to next example...")

        example_2_conversation_history()
        input("\nPress Enter to continue to next example...")

        example_3_different_models()
        input("\nPress Enter to continue to next example...")

        example_4_non_streaming()
        input("\nPress Enter to continue to next example...")

        example_5_manage_conversations()
        input("\nPress Enter to start interactive mode...")

        # Interactive mode
        interactive_mode()

    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Could not connect to the API server.")
        print("Make sure the server is running with: python run.py")
    except Exception as e:
        print(f"\n❌ Error: {e}")


if __name__ == "__main__":
    main()
