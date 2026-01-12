import litellm
from typing import List, Dict, AsyncGenerator, Optional
from app.models import Message
from app.config import settings


class LLMService:
    """Service for interacting with LLM providers via LiteLLM."""

    def __init__(self):
        # Set LiteLLM to suppress unnecessary logs
        litellm.suppress_debug_info = True
        # Enable streaming
        litellm.stream = True

    def _messages_to_dict(self, messages: List[Message]) -> List[Dict[str, str]]:
        """Convert Message objects to LiteLLM format."""
        return [{"role": msg.role, "content": msg.content} for msg in messages]

    async def chat_completion_stream(
        self,
        messages: List[Message],
        model: str,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
    ) -> AsyncGenerator[str, None]:
        """
        Generate streaming chat completion.

        Args:
            messages: List of conversation messages
            model: Model identifier (e.g., "gpt-4", "claude-3-opus-20240229")
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate

        Yields:
            Chunks of generated text
        """
        messages_dict = self._messages_to_dict(messages)

        kwargs = {
            "model": model,
            "messages": messages_dict,
            "temperature": temperature,
            "stream": True,
        }

        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        try:
            response = await litellm.acompletion(**kwargs)

            async for chunk in response:
                if hasattr(chunk, "choices") and len(chunk.choices) > 0:
                    delta = chunk.choices[0].delta
                    if hasattr(delta, "content") and delta.content:
                        yield delta.content

        except Exception as e:
            raise Exception(f"LLM completion error: {str(e)}")

    async def chat_completion(
        self,
        messages: List[Message],
        model: str,
        temperature: float = 0.7,
        max_tokens: Optional[int] = None,
    ) -> str:
        """
        Generate non-streaming chat completion.

        Args:
            messages: List of conversation messages
            model: Model identifier
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate

        Returns:
            Generated response text
        """
        messages_dict = self._messages_to_dict(messages)

        kwargs = {
            "model": model,
            "messages": messages_dict,
            "temperature": temperature,
            "stream": False,
        }

        if max_tokens:
            kwargs["max_tokens"] = max_tokens

        try:
            response = await litellm.acompletion(**kwargs)
            return response.choices[0].message.content

        except Exception as e:
            raise Exception(f"LLM completion error: {str(e)}")

    @staticmethod
    def get_available_models() -> List[Dict[str, str]]:
        """
        Get list of commonly available models.

        Returns:
            List of model information dictionaries
        """
        return [
            {"id": "gpt-4", "provider": "openai", "description": "Most capable GPT-4 model"},
            {"id": "gpt-4-turbo", "provider": "openai", "description": "Faster GPT-4 with vision"},
            {"id": "gpt-3.5-turbo", "provider": "openai", "description": "Fast and cost-effective"},
            {"id": "claude-3-opus-20240229", "provider": "anthropic", "description": "Most capable Claude model"},
            {"id": "claude-3-sonnet-20240229", "provider": "anthropic", "description": "Balanced performance and speed"},
            {"id": "claude-3-haiku-20240307", "provider": "anthropic", "description": "Fastest Claude model"},
            {"id": "gemini/gemini-2.5-flash", "provider": "google", "description": "Latest Gemini 2.5 Flash (stable)"},
            {"id": "gemini/gemini-2.0-flash", "provider": "google", "description": "Gemini 2.0 Flash"},
            {"id": "gemini/gemini-2.0-flash-exp", "provider": "google", "description": "Gemini 2.0 Flash Experimental"},
            {"id": "gemini/gemini-flash-latest", "provider": "google", "description": "Latest Gemini Flash"},
            {"id": "gemini/gemini-pro-latest", "provider": "google", "description": "Latest Gemini Pro"},
            {"id": "command-r-plus", "provider": "cohere", "description": "Cohere's most capable model"},
            {"id": "command-r", "provider": "cohere", "description": "Cohere's balanced model"},
        ]


# Global LLM service instance
llm_service = LLMService()
