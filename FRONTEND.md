# Frontend Documentation

A modern, responsive chat interface for the LLM Lite API built with vanilla HTML, CSS, and JavaScript.

## Features

- **Real-time Chat Interface**: Interactive chat with AI models
- **Streaming Support**: See responses as they're generated
- **Model Selection**: Choose from multiple LLM providers (OpenAI, Google Gemini, Anthropic, Cohere)
- **Conversation Management**: Create, view, and delete conversation history
- **Temperature Control**: Adjust response creativity with a slider
- **Responsive Design**: Works on desktop and mobile devices
- **Modern UI**: Clean, intuitive interface with smooth animations

## Quick Start

### Option 1: Integrated with FastAPI (Recommended)

The frontend is automatically served by the FastAPI backend:

1. Start the FastAPI server:
```bash
python run.py
```

2. Open your browser and go to:
```
http://localhost:8000
```

That's it! The frontend will load automatically.

### Option 2: Serve Separately

If you want to serve the frontend separately (for development):

1. Start the FastAPI backend:
```bash
python run.py
```

2. In a new terminal, navigate to the frontend directory:
```bash
cd frontend
```

3. Serve with Python's built-in HTTP server:
```bash
python -m http.server 8080
```

4. Open your browser and go to:
```
http://localhost:8080
```

**Note**: If serving separately, update the `API_BASE_URL` in `app.js` if needed.

## Usage Guide

### Starting a New Chat

1. Click the "➕ New Chat" button in the sidebar
2. Select a model from the dropdown (e.g., GPT-3.5 Turbo, Gemini 1.5 Flash)
3. Type your message in the input box
4. Press Enter or click the send button (➤)

### Using Quick Actions

When you start a new chat, you'll see quick action buttons with example prompts. Click any of them to quickly start a conversation.

### Adjusting Settings

**Model Selection**:
- Choose from OpenAI, Google Gemini, Anthropic Claude, or Cohere models
- Different models have different capabilities and costs

**Temperature** (0.0 - 2.0):
- **Low (0.0-0.3)**: More focused and deterministic responses
- **Medium (0.5-0.9)**: Balanced creativity and coherence
- **High (1.0-2.0)**: More creative and varied responses

**Streaming**:
- Toggle streaming to see responses as they're generated
- Disable for complete responses all at once

### Managing Conversations

**View Past Conversations**:
- All conversations are listed in the "Recent Chats" section
- Click any conversation to load it

**Delete Conversations**:
- Open the conversation you want to delete
- Click the trash icon (🗑️) in the header
- Confirm deletion

**Clear Current Chat**:
- Click "➕ New Chat" to start fresh

## File Structure

```
frontend/
├── index.html      # Main HTML structure
├── style.css       # All styling and animations
└── app.js          # JavaScript for API integration
```

## Features Breakdown

### User Interface Components

**Sidebar**:
- New Chat button
- Model selection dropdown
- Temperature slider
- Stream toggle
- Recent conversations list
- API connection status

**Main Chat Area**:
- Chat header with conversation info
- Messages container with scrolling
- User and assistant message bubbles
- Typing indicator for responses
- Welcome message with quick actions

**Input Area**:
- Auto-resizing textarea
- Character counter
- Send button
- Keyboard shortcuts (Enter to send, Shift+Enter for newline)

### Technical Features

**API Integration**:
- Health check on page load
- RESTful API calls for all operations
- Server-Sent Events (SSE) for streaming
- Error handling with user feedback

**State Management**:
- Track current conversation ID
- Manage processing state
- Update UI based on API responses

**Responsive Design**:
- Mobile-friendly layout
- Adaptive sidebar
- Touch-friendly controls

## Customization

### Changing Colors

Edit the CSS variables in `style.css`:

```css
:root {
    --primary-color: #2563eb;        /* Main brand color */
    --primary-hover: #1d4ed8;        /* Hover state */
    --bg-primary: #ffffff;           /* Main background */
    --text-primary: #0f172a;         /* Main text */
    /* ... more variables */
}
```

### Adding Models

Add new models to the select element in `index.html`:

```html
<optgroup label="Your Provider">
    <option value="model-id">Model Name</option>
</optgroup>
```

### Modifying API Endpoint

Update the `API_BASE_URL` in `app.js`:

```javascript
const API_BASE_URL = 'http://your-api-url:port';
```

## Keyboard Shortcuts

- **Enter**: Send message
- **Shift + Enter**: New line in message
- **Ctrl/Cmd + K**: Focus message input (custom - not implemented)

## Browser Support

The frontend works on all modern browsers:
- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Troubleshooting

### Frontend Not Loading

1. Check if the FastAPI server is running:
```bash
curl http://localhost:8000/health
```

2. Verify frontend files exist in the `frontend/` directory

3. Check browser console for errors (F12)

### API Connection Failed

1. Verify the API URL in `app.js` matches your server
2. Check CORS settings in FastAPI
3. Ensure the backend is running and healthy

### Streaming Not Working

1. Make sure "Enable Streaming" is checked
2. Verify your browser supports Server-Sent Events
3. Check network tab for SSE connection

### Messages Not Appearing

1. Check browser console for JavaScript errors
2. Verify API responses in Network tab
3. Clear browser cache and reload

## Performance Tips

1. **Use Streaming**: Better user experience for long responses
2. **Clear Old Conversations**: Delete conversations you don't need
3. **Choose Appropriate Models**: Faster models like GPT-3.5-turbo or Gemini Flash for quick tasks
4. **Adjust Temperature**: Lower temperature = faster, more predictable responses

## Security Notes

- The frontend makes direct API calls from the browser
- Ensure your backend has proper CORS configuration
- API keys are stored on the server, never in the frontend
- Consider adding authentication for production use

## Future Enhancements

Potential improvements (not yet implemented):

- [ ] Markdown rendering for formatted responses
- [ ] Code syntax highlighting
- [ ] File upload support
- [ ] Export conversations
- [ ] Dark mode toggle
- [ ] User authentication
- [ ] Conversation search
- [ ] Message editing
- [ ] Response regeneration

## Development

### Making Changes

1. Edit the HTML, CSS, or JavaScript files
2. Refresh your browser to see changes
3. Use browser DevTools for debugging

### Adding Features

The codebase is structured for easy extension:

- **UI Changes**: Edit `index.html` and `style.css`
- **API Integration**: Modify `app.js`
- **New Endpoints**: Add fetch calls in `app.js`

### Testing

Test the frontend by:

1. Starting the backend with test data
2. Opening the browser DevTools (F12)
3. Monitoring console for errors
4. Testing all features manually

## Contributing

When contributing to the frontend:

1. Maintain the existing code style
2. Test on multiple browsers
3. Ensure mobile responsiveness
4. Add comments for complex logic
5. Update this documentation

## Support

For issues or questions:

1. Check the main README.md
2. Review browser console for errors
3. Verify API connectivity
4. Check GitHub issues

## License

Same as the main project (MIT License)
