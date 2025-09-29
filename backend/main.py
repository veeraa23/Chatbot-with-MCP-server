"""
FastAPI backend with Azure OpenAI and MCP integration
Using langchain-mcp-adapters official patterns
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app import ChatService, ChatRequest, ChatResponse, get_settings

# Global chat service instance
chat_service = ChatService()

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan management"""
    # Startup
    print("🚀 Starting Azure OpenAI Chatbot with MCP...")
    # Temporarily disabled for testing - uncomment when Azure OpenAI is configured
    # await chat_service.initialize_azure_agent()
    yield
    # Shutdown
    print("🛑 Shutting down...")
    await chat_service.cleanup()

# Initialize FastAPI with lifespan
settings = get_settings()
app = FastAPI(
    title="Azure OpenAI + MCP Chatbot",
    description="FastAPI backend using Azure OpenAI, LangChain, and MCP tools",
    version="1.0.0",
    lifespan=lifespan
)

# CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure for your frontend
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {
        "message": "Azure OpenAI Chatbot with MCP is running! 🤖", 
        "version": "1.0.0",
        "azure_model": settings.azure_deployment_name,
        "mcp_tools": "Stock Price Server",
        "endpoints": {
            "chat": "/chat",
            "health": "/health", 
            "history": "/history/{session_id}",
            "clear": "/chat/{session_id}"
        }
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "azure-openai-mcp-chatbot",
        "azure_configured": bool(settings.azure_openai_api_key),
        "mcp_server_path": settings.mcp_stock_server_path
    }

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Main chat endpoint for frontend integration
    Handles Azure OpenAI + MCP tool integration
    """
    try:
        # Process with Azure OpenAI + MCP tools
        ai_response = await chat_service.process_message(
            message=request.message,
            session_id=request.session_id
        )
        
        return ChatResponse(
            message=ai_response,
            session_id=request.session_id,
            model_used=settings.azure_deployment_name,
            tools_used=["Stock Price MCP Server"] if "stock" in request.message.lower() else []
        )
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Chat processing failed: {str(e)}"
        )

@app.get("/history/{session_id}")
async def get_history(session_id: str):
    """Get conversation history for session"""
    history = chat_service.get_session_history(session_id)
    return {"session_id": session_id, "message_count": len(history), "history": history}

@app.delete("/chat/{session_id}")
async def clear_session(session_id: str):
    """Clear specific chat session"""
    success = chat_service.clear_session(session_id)
    return {"success": success, "message": f"Session {session_id} {'cleared' if success else 'not found'}"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
