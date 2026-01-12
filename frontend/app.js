// Configuration
const API_BASE_URL = 'http://localhost:8000';

// State
let currentConversationId = null;
let isProcessing = false;

// DOM Elements
const messagesContainer = document.getElementById('messagesContainer');
const messageInput = document.getElementById('messageInput');
const sendBtn = document.getElementById('sendBtn');
const newChatBtn = document.getElementById('newChatBtn');
const clearChatBtn = document.getElementById('clearChatBtn');
const modelSelect = document.getElementById('modelSelect');
const temperatureSlider = document.getElementById('temperatureSlider');
const temperatureValue = document.getElementById('temperatureValue');
const streamToggle = document.getElementById('streamToggle');
const charCount = document.getElementById('charCount');
const apiStatus = document.getElementById('apiStatus');
const conversationsList = document.getElementById('conversationsList');
const chatTitle = document.getElementById('chatTitle');
const chatModel = document.getElementById('chatModel');

// Initialize
document.addEventListener('DOMContentLoaded', () => {
    checkApiHealth();
    loadConversations();
    setupEventListeners();
    autoResizeTextarea();
});

// Setup Event Listeners
function setupEventListeners() {
    sendBtn.addEventListener('click', sendMessage);
    newChatBtn.addEventListener('click', startNewChat);
    clearChatBtn.addEventListener('click', clearCurrentChat);

    messageInput.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });

    messageInput.addEventListener('input', () => {
        charCount.textContent = `${messageInput.value.length} characters`;
        autoResizeTextarea();
    });

    temperatureSlider.addEventListener('input', (e) => {
        temperatureValue.textContent = e.target.value;
    });

    modelSelect.addEventListener('change', () => {
        chatModel.textContent = modelSelect.options[modelSelect.selectedIndex].text;
    });

    // Quick action buttons
    document.addEventListener('click', (e) => {
        if (e.target.classList.contains('quick-action')) {
            const prompt = e.target.getAttribute('data-prompt');
            messageInput.value = prompt;
            sendMessage();
        }
    });
}

// Auto-resize textarea
function autoResizeTextarea() {
    messageInput.style.height = 'auto';
    messageInput.style.height = messageInput.scrollHeight + 'px';
}

// Check API Health
async function checkApiHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        const data = await response.json();

        if (data.status === 'healthy') {
            apiStatus.classList.add('connected');
            apiStatus.querySelector('.status-text').textContent = 'Connected';
        } else {
            throw new Error('API not healthy');
        }
    } catch (error) {
        apiStatus.classList.add('error');
        apiStatus.querySelector('.status-text').textContent = 'Disconnected';
        console.error('API Health Check Failed:', error);
    }
}

// Load Conversations
async function loadConversations() {
    try {
        const response = await fetch(`${API_BASE_URL}/conversations`);
        const data = await response.json();

        conversationsList.innerHTML = '';

        if (data.conversations.length === 0) {
            conversationsList.innerHTML = '<p style="color: var(--text-secondary); font-size: 0.875rem;">No conversations yet</p>';
            return;
        }

        data.conversations.forEach(conv => {
            const convItem = document.createElement('div');
            convItem.className = 'conversation-item';
            if (conv.id === currentConversationId) {
                convItem.classList.add('active');
            }

            const date = new Date(conv.updated_at);
            const timeStr = date.toLocaleString();

            convItem.innerHTML = `
                <div class="conversation-title">Conversation</div>
                <div class="conversation-meta">${conv.message_count} messages • ${timeStr}</div>
            `;

            convItem.addEventListener('click', () => loadConversation(conv.id));
            conversationsList.appendChild(convItem);
        });
    } catch (error) {
        console.error('Failed to load conversations:', error);
    }
}

// Load Conversation
async function loadConversation(conversationId) {
    try {
        const response = await fetch(`${API_BASE_URL}/conversations/${conversationId}`);
        const data = await response.json();

        currentConversationId = conversationId;
        messagesContainer.innerHTML = '';

        // Display messages
        data.messages.forEach(msg => {
            addMessage(msg.content, msg.role);
        });

        // Update UI
        chatTitle.textContent = `Conversation ${conversationId.substring(0, 8)}`;
        chatModel.textContent = modelSelect.options[modelSelect.selectedIndex].text;

        // Update active conversation in sidebar
        loadConversations();

        // Scroll to bottom
        scrollToBottom();
    } catch (error) {
        console.error('Failed to load conversation:', error);
        showError('Failed to load conversation');
    }
}

// Send Message
async function sendMessage() {
    const message = messageInput.value.trim();

    if (!message || isProcessing) {
        return;
    }

    // Clear welcome message if present
    const welcomeMsg = messagesContainer.querySelector('.welcome-message');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }

    // Add user message to UI
    addMessage(message, 'user');

    // Clear input
    messageInput.value = '';
    charCount.textContent = '0 characters';
    autoResizeTextarea();

    // Disable send button
    isProcessing = true;
    sendBtn.disabled = true;

    // Prepare request
    const requestBody = {
        message: message,
        model: modelSelect.value,
        temperature: parseFloat(temperatureSlider.value),
        stream: streamToggle.checked
    };

    if (currentConversationId) {
        requestBody.conversation_id = currentConversationId;
    }

    try {
        if (streamToggle.checked) {
            await sendStreamingMessage(requestBody);
        } else {
            await sendNonStreamingMessage(requestBody);
        }

        // Update conversation list
        loadConversations();
    } catch (error) {
        console.error('Failed to send message:', error);
        showError('Failed to send message. Please check your API connection.');
    } finally {
        isProcessing = false;
        sendBtn.disabled = false;
        messageInput.focus();
    }
}

// Send Streaming Message
async function sendStreamingMessage(requestBody) {
    // Add typing indicator
    const typingIndicator = addTypingIndicator();

    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestBody)
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        // Remove typing indicator
        typingIndicator.remove();

        // Create assistant message container
        const messageDiv = createMessageElement('', 'assistant');
        const contentDiv = messageDiv.querySelector('.message-content');

        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        let buffer = '';
        let fullMessage = '';

        while (true) {
            const { done, value } = await reader.read();

            if (done) break;

            buffer += decoder.decode(value, { stream: true });
            const lines = buffer.split('\n');
            buffer = lines.pop();

            for (const line of lines) {
                if (line.startsWith('data: ')) {
                    try {
                        const data = JSON.parse(line.substring(6));

                        if (data.chunk) {
                            fullMessage += data.chunk;
                            contentDiv.textContent = fullMessage;
                            scrollToBottom();
                        }

                        if (data.conversation_id) {
                            currentConversationId = data.conversation_id;
                            chatTitle.textContent = `Conversation ${data.conversation_id.substring(0, 8)}`;
                        }
                    } catch (e) {
                        console.error('Failed to parse SSE data:', e);
                    }
                }
            }
        }
    } catch (error) {
        typingIndicator.remove();
        throw error;
    }
}

// Send Non-Streaming Message
async function sendNonStreamingMessage(requestBody) {
    // Add typing indicator
    const typingIndicator = addTypingIndicator();

    try {
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestBody)
        });

        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }

        const data = await response.json();

        // Remove typing indicator
        typingIndicator.remove();

        // Add assistant message
        addMessage(data.message, 'assistant');

        // Update conversation ID
        currentConversationId = data.conversation_id;
        chatTitle.textContent = `Conversation ${data.conversation_id.substring(0, 8)}`;

        scrollToBottom();
    } catch (error) {
        typingIndicator.remove();
        throw error;
    }
}

// Add Message to UI
function addMessage(content, role) {
    const messageDiv = createMessageElement(content, role);
    messagesContainer.appendChild(messageDiv);
    scrollToBottom();
}

// Create Message Element
function createMessageElement(content, role) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}`;

    const avatar = role === 'user' ? '👤' : '🤖';

    messageDiv.innerHTML = `
        <div class="message-avatar">${avatar}</div>
        <div class="message-content">${escapeHtml(content)}</div>
    `;

    messagesContainer.appendChild(messageDiv);
    return messageDiv;
}

// Add Typing Indicator
function addTypingIndicator() {
    const indicatorDiv = document.createElement('div');
    indicatorDiv.className = 'message assistant';
    indicatorDiv.id = 'typing-indicator';

    indicatorDiv.innerHTML = `
        <div class="message-avatar">🤖</div>
        <div class="message-content">
            <div class="typing-indicator">
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
                <div class="typing-dot"></div>
            </div>
        </div>
    `;

    messagesContainer.appendChild(indicatorDiv);
    scrollToBottom();
    return indicatorDiv;
}

// Start New Chat
function startNewChat() {
    currentConversationId = null;
    messagesContainer.innerHTML = `
        <div class="welcome-message">
            <h2>👋 Welcome to LLM Lite Chat</h2>
            <p>Select a model and start chatting with AI</p>
            <div class="quick-actions">
                <button class="quick-action" data-prompt="Explain quantum computing in simple terms">
                    🔬 Explain quantum computing
                </button>
                <button class="quick-action" data-prompt="Write a short story about AI">
                    📝 Write a story
                </button>
                <button class="quick-action" data-prompt="What are the benefits of machine learning?">
                    🤖 Machine learning benefits
                </button>
            </div>
        </div>
    `;
    chatTitle.textContent = 'New Conversation';
    loadConversations();
    messageInput.focus();
}

// Clear Current Chat
async function clearCurrentChat() {
    if (!currentConversationId) {
        startNewChat();
        return;
    }

    if (!confirm('Are you sure you want to delete this conversation?')) {
        return;
    }

    try {
        await fetch(`${API_BASE_URL}/conversations/${currentConversationId}`, {
            method: 'DELETE'
        });

        startNewChat();
        showSuccess('Conversation deleted');
    } catch (error) {
        console.error('Failed to delete conversation:', error);
        showError('Failed to delete conversation');
    }
}

// Utility Functions
function scrollToBottom() {
    messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML.replace(/\n/g, '<br>');
}

function showError(message) {
    // You could implement a toast notification here
    console.error(message);
    alert(message);
}

function showSuccess(message) {
    // You could implement a toast notification here
    console.log(message);
}
