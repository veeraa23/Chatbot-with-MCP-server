# 🤖 Azure OpenAI + MCP Chatbot

A full-stack intelligent chatbot application built with **Azure OpenAI**, **MCP (Model Context Protocol)**, **FastAPI**, and **React**. Features real-time stock market data integration and extensible tool architecture.

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/React-18+-61dafb.svg)](https://reactjs.org)
[![Azure OpenAI](https://img.shields.io/badge/Azure%20OpenAI-API-orange.svg)](https://azure.microsoft.com/en-us/products/ai-services/openai-service)
[![MCP](https://img.shields.io/badge/MCP-Protocol-purple.svg)](https://github.com/modelcontextprotocol)

## ✨ Features

### 🧠 **AI-Powered Chat**
- **Azure OpenAI Integration** with GPT-4 support
- **LangChain ReAct Agent** for intelligent reasoning and tool usage
- **Conversation Memory** with persistent session management
- **Streaming Responses** for real-time interaction

### 📊 **Stock Market Integration**
- **Real-time Stock Prices** for major companies (Microsoft, Amazon, Google, Apple)
- **Market Status Indicators** (Open/Closed based on time)
- **Price Variations** with realistic market fluctuations
- **Comprehensive Stock Data** including sectors, symbols, and change percentages

### 🔧 **MCP Architecture**
- **Extensible Tool System** using Model Context Protocol
- **Process Isolation** for reliability and scalability
- **Multi-language Support** for MCP servers
- **Easy Tool Addition** without code changes to main application

### 🚀 **Production Ready**
- **FastAPI Backend** with automatic OpenAPI documentation
- **React Frontend** with modern UI/UX
- **CORS Support** for cross-origin requests
- **Error Handling** with graceful fallbacks
- **Rate Limiting** and input validation

## 🏗️ Architecture

```
┌─────────────────────┐    HTTP/REST    ┌─────────────────────┐
│   React Frontend    │◄──────────────►│   FastAPI Backend   │
│                     │                │                     │
│ • Modern UI         │                │ • Chat Service      │
│ • Real-time Chat    │                │ • Azure OpenAI      │
│ • Error Handling    │                │ • Session Mgmt      │
└─────────────────────┘                └─────────────────────┘
                                                   │
                                                   │ MCP Protocol
                                                   │ (stdio)
                                                   ▼
                                       ┌─────────────────────┐
                                       │   MCP Stock Server  │
                                       │                     │
                                       │ • Stock Prices      │
                                       │ • Market Data       │
                                       │ • Real-time Updates │
                                       └─────────────────────┘
```

## 📁 Project Structure

```
mcp-chat/
├── 📁 backend/                 # FastAPI Backend
│   ├── 📄 main.py             # Application entry point
│   ├── 📁 app/
│   │   ├── 📄 chat_service.py # Azure OpenAI + MCP integration
│   │   ├── 📄 models.py       # Pydantic data models
│   │   ├── 📄 config.py       # Configuration management
│   │   └── 📄 __init__.py     # Package exports
│   ├── 📁 mcp_servers/
│   │   └── 📄 stock_server.py # Stock price MCP server
│   ├── 📄 requirements.txt    # Python dependencies
│   └── 📄 .env.example       # Environment template
├── 📁 frontend/               # React Frontend
│   ├── 📁 src/
│   │   ├── 📄 App.js         # Main application component
│   │   ├── 📁 components/
│   │   │   └── 📄 Chatbot.js # Chat interface component
│   │   └── 📄 config.js      # Frontend configuration
│   ├── 📄 package.json       # Node.js dependencies
│   └── 📄 .env.example       # Environment template
├── 📄 README.md              # This file
├── 📄 .gitignore            # Git ignore patterns
├── 📄 start_backend.bat     # Quick backend startup
└── 📄 start_frontend.bat    # Quick frontend startup
```

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+** with pip
- **Node.js 16+** with npm
- **Azure OpenAI** subscription and API key

### 1️⃣ Clone Repository
```bash
git clone <your-repo-url>
cd mcp-chat
```

### 2️⃣ Backend Setup

```bash
# Create and activate virtual environment
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp .env.example .env
# Edit .env with your Azure OpenAI credentials
```

**Required Environment Variables:**
```env
AZURE_OPENAI_API_KEY=your_api_key_here
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
AZURE_DEPLOYMENT_NAME=gpt-4
```

### 3️⃣ Frontend Setup

```bash
cd frontend
npm install
```

### 4️⃣ Start Application

**Option 1: Manual Start**
```bash
# Terminal 1 - Backend
cd backend
python main.py

# Terminal 2 - Frontend  
cd frontend
npm start
```

**Option 2: Quick Start Scripts**
```bash
# Windows
start_backend.bat
start_frontend.bat

# The frontend will open at http://localhost:3000
# The backend API will be available at http://localhost:8000
```

## 🔧 Configuration

### Backend Configuration (`backend/.env`)
```env
# Azure OpenAI Settings
AZURE_OPENAI_API_KEY=your_azure_openai_api_key
AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
AZURE_OPENAI_API_VERSION=2024-02-01
AZURE_DEPLOYMENT_NAME=gpt-4

# Optional: Authentication method
AZURE_AUTH_METHOD=api_key  # or "default_credential"
```

### Frontend Configuration (`frontend/.env`)
```env
# Backend API URL
REACT_APP_API_URL=http://localhost:8000
```

## 📚 API Documentation

Once the backend is running, visit:
- **Interactive API Docs**: http://localhost:8000/docs
- **Alternative Docs**: http://localhost:8000/redoc

### Key Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Application status and info |
| `GET` | `/health` | Health check |
| `POST` | `/chat` | Send chat message |
| `GET` | `/history/{session_id}` | Get conversation history |
| `DELETE` | `/chat/{session_id}` | Clear chat session |

### Example API Usage

```bash
# Send a chat message
curl -X POST "http://localhost:8000/chat" \
  -H "Content-Type: application/json" \
  -d '{
    "message": "What is Microsoft stock price?",
    "session_id": "user-123"
  }'

# Response
{
  "message": "Microsoft Corporation (MSFT)\nCurrent Price: $415.50 USD\nChange: +$2.30 (+0.56%)\nMarket Status: OPEN\nSector: Technology\nLast Updated: 2025-01-15 14:30:45",
  "session_id": "user-123",
  "model_used": "gpt-4",
  "tools_used": ["Stock Price MCP Server"]
}
```

## 🛠️ Available MCP Tools

### Stock Price Tools

| Tool | Description | Example Usage |
|------|-------------|---------------|
| `get_stock_price(company)` | Get current stock price | "What's Microsoft's stock price?" |
| `list_available_stocks()` | List all available stocks | "What stocks can you check?" |
| `get_market_summary()` | Market overview | "Give me a market summary" |

### Supported Stocks
- **Microsoft (MSFT)** - Technology
- **Amazon (AMZN)** - Consumer Discretionary  
- **Google/Alphabet (GOOGL)** - Technology
- **Apple (AAPL)** - Technology

## 🧪 Testing

### Test the Integration

1. **Start both servers** (backend on :8000, frontend on :3000)
2. **Open frontend** at http://localhost:3000
3. **Try these queries:**
   - "Hello, how are you?" (basic chat)
   - "What's Microsoft's stock price?" (MCP tool usage)
   - "Show me a market summary" (advanced tool usage)
   - "List available stocks" (tool discovery)

### Expected Behavior
- ✅ AI responds to general queries
- ✅ Stock queries trigger MCP tools
- ✅ Tool usage indicators appear in UI
- ✅ Conversation history is maintained
- ✅ Error handling for offline scenarios

## 🔍 Troubleshooting

### Common Issues

**Backend won't start:**
```bash
# Check Python version
python --version  # Should be 3.8+

# Verify dependencies
pip install -r requirements.txt

# Check Azure OpenAI credentials
echo $AZURE_OPENAI_API_KEY
```

**Frontend connection errors:**
```bash
# Verify backend is running
curl http://localhost:8000/health

# Check CORS configuration
# Should allow localhost:3000
```

**MCP tools not working:**
```bash
# Test MCP server directly
cd backend
python mcp_servers/stock_server.py

# Check MCP server path in config
```

### Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| "401 Access denied" | Invalid Azure OpenAI credentials | Check `.env` file |
| "Connection refused" | Backend not running | Start backend server |
| "MCP server failed" | Stock server issues | Check Python path |
| "CORS error" | Frontend/backend mismatch | Verify ports and CORS config |

## 🚀 Deployment

### Docker Deployment

**Backend Dockerfile:**
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install -r requirements.txt
COPY backend/ .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Frontend Dockerfile:**
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY frontend/package*.json ./
RUN npm ci
COPY frontend/ .
RUN npm run build
FROM nginx:alpine
COPY --from=0 /app/build /usr/share/nginx/html
```

### Environment-Specific Configs

**Development:**
```env
DEBUG=true
LOG_LEVEL=DEBUG
CORS_ORIGINS=["http://localhost:3000"]
```

**Production:**
```env
DEBUG=false
LOG_LEVEL=INFO
CORS_ORIGINS=["https://yourdomain.com"]
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/amazing-feature`
3. **Commit changes**: `git commit -m 'Add amazing feature'`
4. **Push to branch**: `git push origin feature/amazing-feature`
5. **Open Pull Request**

### Development Guidelines

- Follow **PEP 8** for Python code
- Use **ESLint** for JavaScript/React
- Add **type hints** for Python functions
- Write **comprehensive docstrings**
- Include **unit tests** for new features

## 📄 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **Azure OpenAI** for powerful language models
- **LangChain** for AI application framework
- **Model Context Protocol** for tool integration standard
- **FastAPI** for modern Python web framework
- **React** for interactive user interfaces

## 📞 Support

- **Issues**: [GitHub Issues](https://github.com/your-username/mcp-chat/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-username/mcp-chat/discussions)
- **Documentation**: [Wiki](https://github.com/your-username/mcp-chat/wiki)

---

**Built with ❤️ using Azure OpenAI, MCP, FastAPI, and React**
