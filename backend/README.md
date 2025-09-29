# Chatbot Backend

A FastAPI-based chatbot backend with Azure OpenAI integration and real-time stock market data capabilities.

## Features

- **Azure OpenAI Integration**: Powered by Azure OpenAI with LangChain for advanced conversational AI
- **Stock Market Data**: Real-time stock prices and market information via MCP server
- **RESTful API**: Clean FastAPI endpoints for chat interactions
- **Conversation Management**: Persistent conversation history
- **CORS Support**: Ready for frontend integration
- **Modular Architecture**: Well-organized codebase with separation of concerns

## Project Structure

```
chatbot-backend/
├── __init__.py                
├── main.py                    # FastAPI app entry point
├── app/                       
│   ├── __init__.py           
│   ├── chat_service.py       # Chat logic with Azure OpenAI + LangChain
│   ├── models.py             # Pydantic models for request/response
│   └── config.py             # Azure OpenAI configuration
├── mcp_servers/              
│   ├── __init__.py           
│   └── stock_server.py       # Stock price MCP server
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (create from .env.example)
└── README.md                 # This file
```

## Setup

### 1. Environment Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### 2. Configuration

1. Create a `.env` file in the root directory and add your Azure OpenAI credentials:
   ```bash
   # Create .env file and add the following variables:
   AZURE_OPENAI_ENDPOINT=https://your-resource.openai.azure.com/
   AZURE_OPENAI_API_KEY=your_api_key_here
   AZURE_OPENAI_DEPLOYMENT_NAME=your_deployment_name
   ```

2. Make sure your Azure OpenAI deployment is set up with a compatible model (GPT-3.5-turbo or GPT-4).

### 3. Running the Server

Start the development server:
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Chat Endpoints

- **POST /api/chat**: Send a chat message
  ```json
  {
    "message": "Hello, how are you?",
    "conversation_id": "optional_conversation_id"
  }
  ```

- **GET /api/chat/history/{conversation_id}**: Get conversation history
- **DELETE /api/chat/history/{conversation_id}**: Clear conversation history

### Stock Data Endpoints

- **GET /api/stock/{symbol}**: Get current stock price
- **GET /api/stock/{symbol}?period=1mo**: Get stock data for specific period
- **POST /api/stock/multiple**: Get data for multiple stocks
- **GET /api/stock/search?q=apple**: Search for stocks

### Health Check

- **GET /health**: Health check endpoint

## Usage Examples

### Basic Chat
```python
import requests

response = requests.post("http://localhost:8000/api/chat", json={
    "message": "What's the current price of Apple stock?",
    "conversation_id": "user123"
})
print(response.json())
```

### Stock Data
```python
import requests

# Get Apple stock price
response = requests.get("http://localhost:8000/api/stock/AAPL")
print(response.json())

# Search for stocks
response = requests.get("http://localhost:8000/api/stock/search?q=microsoft")
print(response.json())
```

## Environment Variables

| Variable | Description | Required |
|----------|-------------|----------|
| `AZURE_OPENAI_ENDPOINT` | Azure OpenAI endpoint URL | Yes |
| `AZURE_OPENAI_API_KEY` | Azure OpenAI API key | Yes |
| `AZURE_OPENAI_API_VERSION` | API version | No (default: 2024-02-15-preview) |
| `AZURE_OPENAI_DEPLOYMENT_NAME` | Deployment name | Yes |
| `FASTAPI_HOST` | Server host | No (default: 0.0.0.0) |
| `FASTAPI_PORT` | Server port | No (default: 8000) |
| `ALLOWED_ORIGINS` | CORS allowed origins | No |
| `LOG_LEVEL` | Logging level | No (default: INFO) |

## Development

### Adding New Features

1. **New API Endpoints**: Add routes in `main.py`
2. **New Models**: Add Pydantic models in `app/models.py`
3. **Chat Logic**: Extend `app/chat_service.py`
4. **MCP Servers**: Add new servers in `mcp_servers/`

### Testing

```bash
# Install development dependencies
pip install pytest pytest-asyncio

# Run tests (when test files are added)
pytest
```

### Code Formatting

```bash
# Install formatting tools
pip install black flake8

# Format code
black .

# Check linting
flake8 .
```

## Deployment

### Docker (Optional)

Create a `Dockerfile`:
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Production Considerations

1. **Security**: Use proper authentication and HTTPS
2. **Database**: Implement persistent storage for conversations
3. **Caching**: Add Redis for improved performance
4. **Monitoring**: Add logging and monitoring solutions
5. **Rate Limiting**: Implement rate limiting for API endpoints

## Troubleshooting

### Common Issues

1. **Azure OpenAI Connection**: Verify endpoint URL and API key
2. **CORS Errors**: Check `ALLOWED_ORIGINS` configuration
3. **Stock Data**: Yahoo Finance API may have rate limits
4. **Dependencies**: Ensure all requirements are installed

### Logs

Check application logs for detailed error information. Set `LOG_LEVEL=DEBUG` for verbose logging.

## License

This project is licensed under the MIT License.
