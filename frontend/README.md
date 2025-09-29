# MCP Chat Frontend

A modern React-based chatbot interface with MCP (Model Context Protocol) integration support.

## Features

- 🎨 **Modern UI Design**: Clean, responsive chatbot interface without the green ball design
- 💬 **Real-time Chat**: Interactive messaging with typing indicators
- 🤖 **AI Integration**: Ready for FastAPI backend with LangChain + MCP
- 📱 **Mobile Responsive**: Works seamlessly on all device sizes
- 🔧 **Mock Responses**: Built-in mock responses for testing (stock prices, general queries)
- ✨ **Suggested Questions**: Quick-start buttons for common queries
- 🗑️ **Clear Chat**: Reset conversation functionality
- 📈 **Stock Price Queries**: Special handling for Microsoft, Google, Amazon stock queries
- ⚡ **Fast Performance**: Optimized React components with proper state management

## Components

### Main Components
- `Chatbot.js` - Main chat interface with modal design
- `ChatbotTrigger.js` - Floating action button to open chat
- `App.js` - Main application wrapper

### Features Implemented
- ✅ Modal-style chatbot overlay
- ✅ Message history with timestamps
- ✅ Typing indicators and loading states
- ✅ Suggested questions with "Show more" functionality
- ✅ Clear chat functionality
- ✅ Error handling
- ✅ Tool usage indicators (shows when MCP tools are used)
- ✅ Mobile-responsive design
- ✅ Mock API responses for testing

## Mock API Responses

The frontend currently includes mock responses for testing:

### Stock Queries
- "Tell me about Microsoft and its stock price" → Returns Microsoft info + $500 stock price + MCP tool indicator
- "What's Amazon's current stock price?" → Returns Amazon info + $500 stock price + MCP tool indicator  
- "Show me Google's stock information" → Returns Google info + $500 stock price + MCP tool indicator

### General Queries
- Company information (Microsoft, Google, Amazon)
- Summary generation requests
- Job fit assessments
- Training style questions
- General AI assistant responses

## Getting Started

```bash
# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build
```

## Backend Integration

The chatbot is configured to connect to a FastAPI backend at `http://localhost:8000/chat`. 

Expected API format:
```json
// Request
{
  "message": "Tell me about Microsoft and its stock price",
  "session_id": "default-session"
}

// Response
{
  "response": "Microsoft Corporation (MSFT) is...",
  "tools_used": ["stock_price_lookup"]
}
```

## Next Steps

1. **Backend Development**: Create FastAPI backend with LangChain + MCP integration
2. **Session Management**: Implement proper user session handling
3. **Real API Integration**: Replace mock responses with actual backend calls
4. **Enhanced Features**: Add file uploads, image support, etc.
5. **Authentication**: Add user authentication if needed

## Technologies Used

- React 18
- Lucide React (icons)
- Axios (HTTP client)
- CSS3 with modern features (backdrop-filter, grid, flexbox)
- Responsive design principles

## Browser Support

- Chrome/Chromium 88+
- Firefox 78+
- Safari 14+
- Edge 88+