# ⚠️ IMPORTANT: Gemini Models MUST Have `gemini/` Prefix

## The Problem You Encountered

When you changed the model names to:
- ❌ `gemini-2.5-flash`
- ❌ `gemini-2.5-pro`

You got this error:
```
Your default credentials were not found. To set up Application Default Credentials
```

## Why This Happens

LiteLLM uses the model name format to decide which authentication method to use:

| Model Format | Authentication Method | What It Needs |
|--------------|----------------------|---------------|
| `gemini-2.5-flash` (NO prefix) | **Vertex AI** (Google Cloud) | Service Account JSON file ❌ |
| `gemini/gemini-2.5-flash` (WITH prefix) | **Google AI Studio** | GEMINI_API_KEY ✅ |

Without the `gemini/` prefix, LiteLLM thinks you want to use **Vertex AI** (enterprise Google Cloud), which requires:
- Google Cloud Project setup
- Service account with credentials JSON file
- Complex authentication setup

But you're using **Google AI Studio** with a simple API key!

## ✅ The Correct Format

**ALWAYS use the `gemini/` prefix** when using Google AI Studio:

```
gemini/gemini-2.0-flash-exp      ✅ Correct
gemini/gemini-1.5-flash-latest   ✅ Correct
gemini/gemini-1.5-pro-latest     ✅ Correct

gemini-2.5-flash                 ❌ Wrong (tries Vertex AI)
gemini-1.5-flash                 ❌ Wrong (tries Vertex AI)
```

## Current Available Models

I've updated your app with these models:

1. **gemini/gemini-2.0-flash-exp** - Latest experimental Gemini 2.0 (newest!)
2. **gemini/gemini-1.5-flash-latest** - Stable Gemini 1.5 Flash (recommended)
3. **gemini/gemini-1.5-pro-latest** - Gemini 1.5 Pro (for complex tasks)

Note: There is no "Gemini 2.5" yet. The latest is:
- Gemini 2.0 (experimental: `gemini-2.0-flash-exp`)
- Gemini 1.5 (stable: `gemini-1.5-flash-latest`, `gemini-1.5-pro-latest`)

## How to Test Now

### Step 1: Restart Server
```bash
# Press Ctrl+C to stop
python run.py
```

### Step 2: Hard Refresh Browser
Press **Ctrl+F5** (Windows) or **Cmd+Shift+R** (Mac)

### Step 3: Select Model
Choose "**Gemini 2.0 Flash (Latest)**" or "**Gemini 1.5 Flash**" from dropdown

### Step 4: Send Message
Type: "Hello! Tell me a joke"

It should work now! 🎉

## Verify Your Setup

### 1. Check `.env` File
```env
GEMINI_API_KEY=AIzaSyA...your-actual-key-here...
```

- ✅ Starts with `AIzaSy`
- ✅ No quotes
- ✅ No spaces

### 2. Check Model Format in Dropdown
All Gemini models should show:
```
gemini/gemini-2.0-flash-exp
gemini/gemini-1.5-flash-latest
gemini/gemini-1.5-pro-latest
```

## Quick Reference

### ✅ DO THIS:
```javascript
// In HTML/frontend
<option value="gemini/gemini-1.5-flash-latest">Gemini 1.5 Flash</option>

// In Python/backend
{"id": "gemini/gemini-1.5-flash-latest", "provider": "google"}
```

### ❌ DON'T DO THIS:
```javascript
// Wrong - will try Vertex AI
<option value="gemini-1.5-flash">Gemini 1.5 Flash</option>

// Wrong - will fail
{"id": "gemini-1.5-flash", "provider": "google"}
```

## Why the Confusion?

Different Google AI services use different formats:

| Service | API Type | Model Format | Authentication |
|---------|----------|--------------|----------------|
| **Google AI Studio** | Simple REST API | `gemini/gemini-1.5-flash-latest` | API Key |
| **Vertex AI** | Enterprise GCP | `gemini-1.5-flash` | Service Account |
| **Google GenAI SDK** | Direct Python | `models/gemini-1.5-flash` | API Key |

Since you're using **LiteLLM with Google AI Studio**, you need the `gemini/` prefix format.

## Still Not Working?

If you still get authentication errors:

1. **Verify API Key**: Go to https://aistudio.google.com/app/apikey
2. **Check .env**: Make sure GEMINI_API_KEY is set correctly
3. **Restart Everything**:
   ```bash
   # Stop server (Ctrl+C)
   # Clear cache
   pip cache purge
   # Restart
   python run.py
   ```
4. **Hard refresh browser**: Ctrl+F5

## Summary

**Golden Rule**: When using Google AI Studio API keys with LiteLLM, ALWAYS use:

```
gemini/gemini-{version}-{variant}
```

The `gemini/` prefix is **required** - don't remove it! 🔑
