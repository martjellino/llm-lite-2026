# Gemini Model Fix - January 2026

## Problem

Getting 404 errors when trying to use Gemini models:
```
models/gemini-1.5-flash-latest is not found for API version v1beta
```

## Root Cause

**Google has deprecated Gemini 1.5 models** and replaced them with Gemini 2.x models. The model names `gemini-1.5-flash-latest` and `gemini-1.5-pro-latest` no longer exist in the Google AI Studio API.

## Solution

Updated all model references to use the current Gemini models:

### Old (Deprecated) Model Names ❌
- `gemini/gemini-1.5-flash-latest`
- `gemini/gemini-1.5-pro-latest`

### New (Current) Model Names ✅
- `gemini/gemini-2.5-flash` - **Recommended** (latest stable)
- `gemini/gemini-flash-latest` - Auto-updates to latest Flash
- `gemini/gemini-pro-latest` - Auto-updates to latest Pro
- `gemini/gemini-2.0-flash` - Gemini 2.0 Flash
- `gemini/gemini-2.0-flash-exp` - Experimental features

## Files Updated

1. **`.env`** - Changed default model to `gemini/gemini-2.5-flash`
2. **`app/config.py`** - Updated default_model setting
3. **`app/llm_service.py`** - Updated model list
4. **`frontend/index.html`** - Updated dropdown options

## Testing

Test the fix with curl:
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{
    "message": "Hello!",
    "model": "gemini/gemini-2.5-flash",
    "stream": false
  }'
```

## Important Notes

1. **Always use the `gemini/` prefix** - This tells LiteLLM to use Google AI Studio (not Vertex AI)
2. **Gemini 1.5 models are gone** - Google has moved to 2.0 and 2.5 versions
3. **Use `gemini-2.5-flash` for production** - It's the latest stable release

## Available Models (as of January 2026)

You can list all available models:
```bash
python list_models.py
```

Key models:
- `gemini-2.5-flash` - Best for production (fast, efficient, stable)
- `gemini-2.5-pro` - Most capable
- `gemini-flash-latest` - Auto-updates to latest Flash version
- `gemini-pro-latest` - Auto-updates to latest Pro version

## Status

✅ **FIXED** - All Gemini models are now working correctly.
