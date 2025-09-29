"""
Chat service using Azure OpenAI with LangChain MCP Adapters
Following the official langchain-mcp-adapters patterns
"""
import os
from typing import Dict, List, Optional
from langchain_openai import AzureChatOpenAI
from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from app.config import get_settings

class ChatService:
    def __init__(self):
        self.agent = None
        self.mcp_client: Optional[MultiServerMCPClient] = None
        self.sessions: Dict[str, List] = {}
        self.settings = get_settings()
    
    async def initialize_azure_agent(self):
        """Initialize Azure OpenAI agent with MCP tools using official patterns"""
        if self.agent:
            return
            
        print("🔄 Initializing Azure OpenAI + MCP integration...")
        
        # Debug: Print configuration
        print(f"🔧 API Key: {'***' + self.settings.azure_openai_api_key[-4:] if self.settings.azure_openai_api_key else 'NOT SET'}")
        print(f"🔧 Endpoint: {self.settings.azure_openai_endpoint}")
        print(f"🔧 Deployment: {self.settings.azure_deployment_name}")
        
        # Setup Azure OpenAI Chat Model
        azure_llm = AzureChatOpenAI(
            azure_deployment=self.settings.azure_deployment_name,
            api_version=self.settings.azure_openai_api_version,
            azure_endpoint=self.settings.azure_openai_endpoint,
            api_key=self.settings.azure_openai_api_key,
            temperature=0.7,
            max_tokens=2000,
            timeout=30,
        )
        print("✅ Azure OpenAI model initialized")
        
        try:
            # Use MultiServerMCPClient as shown in documentation
            self.mcp_client = MultiServerMCPClient({
                "stocks": {
                    "command": "python",
                    "args": [self.settings.mcp_stock_server_path],
                    "transport": "stdio",
                }
            })
            
            # Get tools from MCP servers
            tools = await self.mcp_client.get_tools()
            print(f"✅ MCP tools loaded: {len(tools)} tools available")
            
            # Print available tools for debugging
            for tool in tools:
                print(f"  📋 Tool: {tool.name} - {tool.description}")
            
            # Create ReAct agent with Azure OpenAI + MCP tools
            # Using the exact pattern from the documentation
            self.agent = create_react_agent(azure_llm, tools)
            print("✅ LangChain ReAct agent with MCP tools created!")
            
        except Exception as e:
            print(f"❌ Error setting up MCP integration: {e}")
            print("⚠️ Creating agent without MCP tools as fallback")
            # Fallback without MCP tools
            self.agent = create_react_agent(azure_llm, [])
    
    async def process_message(self, message: str, session_id: str = "default") -> str:
        """Process message using Azure OpenAI with MCP tools"""
        
        # Initialize agent if needed
        if not self.agent:
            await self.initialize_azure_agent()
        
        # Initialize session if not exists
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        
        try:
            print(f"💭 Processing with Azure OpenAI: {message[:50]}...")
            
            # Use the agent.ainvoke pattern from documentation
            response = await self.agent.ainvoke({
                "messages": [("user", message)]
            })
            
            # Extract the final AI response
            ai_message = response["messages"][-1].content
            
            # Store conversation
            self.sessions[session_id].extend([
                {"role": "user", "content": message, "timestamp": "now"},
                {"role": "assistant", "content": ai_message, "timestamp": "now"}
            ])
            
            print("✅ Azure OpenAI response with MCP tools generated")
            return ai_message
            
        except Exception as e:
            error_response = f"I apologize, but I encountered an error: {str(e)}"
            print(f"❌ Processing error: {e}")
            return error_response
    
    def get_session_history(self, session_id: str) -> List[Dict]:
        """Get conversation history"""
        return self.sessions.get(session_id, [])
    
    def clear_session(self, session_id: str) -> bool:
        """Clear session history"""
        if session_id in self.sessions:
            del self.sessions[session_id]
            return True
        return False
    
    async def cleanup(self):
        """Cleanup MCP connections"""
        if self.mcp_client:
            # Close MCP client connections if needed
            pass
