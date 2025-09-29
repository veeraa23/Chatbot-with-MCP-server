import os
from functools import lru_cache
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """Application settings for Azure OpenAI with MCP"""
    
    # API Configuration
    app_name: str = "Azure OpenAI Chatbot with MCP"
    version: str = "1.0.0"
    
    # Azure OpenAI Configuration
    azure_openai_api_key: str = os.getenv("AZURE_OPENAI_API_KEY", "")
    azure_openai_endpoint: str = os.getenv("AZURE_OPENAI_ENDPOINT", "")
    azure_openai_api_version: str = os.getenv("AZURE_OPENAI_API_VERSION", "2024-02-01")
    azure_deployment_name: str = os.getenv("AZURE_DEPLOYMENT_NAME", "gpt-4")
    
    # Authentication method: "api_key" or "default_credential" 
    azure_auth_method: str = os.getenv("AZURE_AUTH_METHOD", "default_credential")
    
    # MCP Server Configuration (using absolute paths as recommended)
    mcp_stock_server_path: str = os.path.abspath("mcp_servers/stock_server.py")
    
    class Config:
        env_file = ".env"
        extra = "ignore"  # Allow extra fields in .env file

@lru_cache()
def get_settings():
    return Settings()
