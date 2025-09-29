// Configuration for the chatbot application
const config = {
  // Backend API configuration
  API_BASE_URL: process.env.REACT_APP_API_URL || 'http://localhost:8000',
  
  // API endpoints
  ENDPOINTS: {
    CHAT: '/chat',
    HEALTH: '/health'
  },
  
  // Default session configuration
  DEFAULT_SESSION_ID: 'default-session',
  
  // Request timeout (in milliseconds)
  REQUEST_TIMEOUT: 30000,
  
  // App metadata
  APP_NAME: 'AI Assistant',
  APP_DESCRIPTION: 'Powered by MCP & LangChain'
};

export default config;
