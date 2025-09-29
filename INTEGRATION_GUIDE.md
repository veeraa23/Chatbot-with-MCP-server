# 🚀 Full-Stack Integration Guide

## Overview
This guide will help you connect and run the Azure OpenAI + MCP chatbot with React frontend and FastAPI backend.

## Prerequisites
- Python 3.8+ with virtual environment activated
- Node.js 16+ for React frontend
- Azure OpenAI API access with credentials

## 🔧 Setup Instructions

### 1. Backend Setup (FastAPI + Azure OpenAI + MCP)

#### Configure Environment Variables
Create `backend/.env` file with your Azure OpenAI credentials:
```env
# Azure OpenAI Configuration
AZURE_OPENAI_API_KEY=your_azure_openai_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
AZURE_DEPLOYMENT_NAME=gpt-4
```

#### Start Backend Server
```bash
# Activate virtual environment (if not already active)
.\venv\Scripts\Activate.ps1

# Navigate to backend directory
cd backend

# Install dependencies (already done)
pip install -r requirements.txt

# Start the FastAPI server
python main.py
```

The backend will start on **http://localhost:8000**

### 2. Frontend Setup (React)

#### Environment Configuration
The frontend is already configured to connect to `http://localhost:8000` by default.
If you need to change this, you can set the environment variable:
```env
REACT_APP_API_URL=http://localhost:8000
```

#### Start Frontend Server
```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (if needed)
npm install

# Start the React development server
npm start
```

The frontend will start on **http://localhost:3000**

## 🔄 Integration Points

### API Endpoints
- **POST /chat** - Main chat endpoint
- **GET /health** - Health check
- **GET /history/{session_id}** - Get chat history
- **DELETE /chat/{session_id}** - Clear chat session

### Data Flow
1. **User Input** → React Frontend
2. **HTTP Request** → FastAPI Backend (`/chat` endpoint)
3. **Azure OpenAI Processing** → With MCP tools integration
4. **Stock Price Tools** → Via MCP Server (if stock queries)
5. **Response** → Back to React Frontend
6. **UI Update** → Display AI response with tool usage info

### MCP Tools Available
- `get_stock_price(company)` - Get stock prices for Microsoft, Amazon, Google
- `list_available_stocks()` - List available stock symbols

## 🧪 Testing the Integration

### 1. Start Both Servers
Run these commands in separate terminal windows:

**Terminal 1 - Backend:**
```bash
.\venv\Scripts\Activate.ps1
cd backend
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm start
```

### 2. Test Basic Chat
1. Open http://localhost:3000
2. Type: "Hello, how are you?"
3. Verify you get a response from Azure OpenAI

### 3. Test MCP Tools Integration
1. Type: "What's the stock price of Microsoft?"
2. Verify the response includes stock price information
3. Check that "Tools: Stock Price MCP Server" appears below the response

### 4. Test Error Handling
1. Stop the backend server
2. Try sending a message from frontend
3. Verify you get a clear error message about backend connection

## 🎯 Quick Start Scripts

Use the provided batch files for easy startup:

**Start Backend:**
```bash
.\start_backend.bat
```

**Start Frontend:**
```bash
.\start_frontend.bat
```

## 🐛 Troubleshooting

### Backend Issues
- **Import Errors**: Make sure virtual environment is activated
- **Azure OpenAI Errors**: Check your `.env` file credentials
- **MCP Server Issues**: Check that `mcp_servers/stock_server.py` exists

### Frontend Issues
- **Connection Refused**: Make sure backend is running on port 8000
- **CORS Errors**: Backend is configured to allow all origins
- **Build Errors**: Run `npm install` to ensure dependencies are installed

### Integration Issues
- **Wrong Response Format**: Fixed - backend now returns `message` field
- **Session Management**: Both frontend and backend use `session_id`
- **Tool Detection**: Backend automatically detects stock-related queries

## 🎨 Features Working

### ✅ Completed Integration
- [x] Backend API endpoints match frontend expectations
- [x] Request/Response models aligned
- [x] Session management working
- [x] Error handling implemented
- [x] MCP tools integration functional
- [x] Real-time chat interface
- [x] Tool usage indicators
- [x] Conversation history
- [x] Clear chat functionality

### 🚀 Ready to Use
The full-stack application is now properly integrated and ready for use!
