# Google Gemini Setup Guide

This guide will help you set up and use Google Gemini with your LLM Lite API.

## Step 1: Get Your Gemini API Key

1. Go to [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Get API Key" or "Create API Key"
4. Copy your API key

## Step 2: Configure Your Application

Add your Gemini API key to the `.env` file:

```env
GEMINI_API_KEY=your-gemini-key-here
```

## Step 3: Use Gemini Models

### Available Gemini Models

The following Gemini models are available:

- **gemini-1.5-pro**: Most capable model with 2M context window, best for complex tasks
- **gemini-1.5-flash**: Fast and efficient, good for most tasks
- **gemini-pro**: Balanced model for general use

### Example Usage

#### Using with Python

```python
import requests

# Simple chat with Gemini
response = requests.post("http://localhost:8000/chat", json={
    "message": "What are the benefits of quantum computing?",
    "model": "gemini-1.5-pro",
    "stream": False
})

print(response.json()['message'])
```

#### Using with curl

```bash
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Explain machine learning in simple terms",
    "model": "gemini-1.5-flash",
    "stream": false
  }'
```

#### Streaming Response

```python
import requests
import json

response = requests.post(
    "http://localhost:8000/chat",
    json={
        "message": "Write a short story about AI",
        "model": "gemini-1.5-pro",
        "stream": True
    },
    stream=True
)

for line in response.iter_lines():
    if line:
        decoded_line = line.decode('utf-8')
        if decoded_line.startswith('data: '):
            json_data = json.loads(decoded_line[6:])
            if 'chunk' in json_data:
                print(json_data['chunk'], end='', flush=True)
```

## Step 4: Set Gemini as Default Model (Optional)

To use Gemini as your default model, update your `.env` file:

```env
DEFAULT_MODEL=gemini-1.5-flash
```

Now all requests without a specified model will use Gemini.

## Features of Gemini Models

### Long Context Window
Gemini 1.5 Pro supports up to 2 million tokens, allowing you to process large documents.

### Multimodal Capabilities
While this API focuses on text, Gemini models support vision and other modalities through the Google AI Studio.

### Cost-Effective
Gemini models, especially Flash, offer excellent performance at competitive pricing.

## Pricing Information

Check the latest pricing at: https://ai.google.dev/pricing

As of now:
- **Gemini 1.5 Flash**: Free tier available, very cost-effective
- **Gemini 1.5 Pro**: Free tier available with generous limits
- **Gemini Pro**: Free tier available

## Tips for Best Results

1. **Use Gemini 1.5 Flash** for most tasks - it's fast and cost-effective
2. **Use Gemini 1.5 Pro** for complex reasoning or when you need the 2M context window
3. **Adjust temperature**: Lower (0.0-0.3) for factual tasks, higher (0.7-1.0) for creative tasks
4. **Stream responses**: Enable streaming for better user experience with long responses

## Troubleshooting

### "Invalid API Key" Error
- Verify your API key is correct in the `.env` file
- Make sure you've saved the `.env` file after adding the key
- Restart the server after updating the `.env` file

### Rate Limit Errors
- Gemini has generous free tier limits
- If you hit limits, wait a moment or upgrade to a paid tier
- Check your quota at https://aistudio.google.com/

### Model Not Found
- Make sure to use the correct model identifier: `gemini-1.5-pro`, `gemini-1.5-flash`, or `gemini-pro`
- For Google AI Studio API, use models WITHOUT the `gemini/` prefix
- The `gemini/` prefix is only for Vertex AI (enterprise Google Cloud setup)

## Example: Conversation with Gemini

```python
import requests

# Start conversation
response1 = requests.post("http://localhost:8000/chat", json={
    "message": "I'm planning a trip to Japan. What are the must-see places?",
    "model": "gemini-1.5-flash",
    "stream": False
})
conv_id = response1.json()['conversation_id']

# Continue conversation
response2 = requests.post("http://localhost:8000/chat", json={
    "message": "How long should I spend in each place?",
    "model": "gemini-1.5-flash",
    "conversation_id": conv_id,
    "stream": False
})

print(response2.json()['message'])
```

## Resources

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Documentation](https://ai.google.dev/docs)
- [LiteLLM Gemini Guide](https://docs.litellm.ai/docs/providers/gemini)

## Support

If you encounter issues:
1. Check the [LiteLLM documentation](https://docs.litellm.ai/)
2. Verify your API key is valid at Google AI Studio
3. Check the server logs for detailed error messages
4. Ensure you're using the latest version of dependencies
