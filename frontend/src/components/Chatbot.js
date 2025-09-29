import React, { useState, useRef, useEffect } from 'react';
import { Send, Sparkles, RotateCcw, Minimize2, Maximize2, Bot, User } from 'lucide-react';
import axios from 'axios';
import config from '../config';
import './Chatbot.css';

const Chatbot = ({ isOpen, onClose, onReopen }) => {
  const [messages, setMessages] = useState([]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef(null);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const handleSendMessage = async (message = inputValue) => {
    if (!message.trim()) return;

    const userMessage = { type: 'user', content: message, timestamp: new Date() };
    setMessages(prev => [...prev, userMessage]);
    setInputValue('');
    setIsLoading(true);

    try {
      // Send request to FastAPI backend
      const response = await axios.post(
        `${config.API_BASE_URL}${config.ENDPOINTS.CHAT}`, 
        {
          message: message,
          session_id: config.DEFAULT_SESSION_ID
        },
        {
          timeout: config.REQUEST_TIMEOUT
        }
      );

      const botMessage = {
        type: 'bot',
        content: response.data.message,
        timestamp: new Date(),
        tools_used: response.data.tools_used || []
      };

      setMessages(prev => [...prev, botMessage]);
    } catch (error) {
      console.error('Error sending message:', error);
      
      let errorContent = `Unable to connect to the AI backend. Please ensure the backend server is running on ${config.API_BASE_URL}`;
      
      // More specific error messages based on error type
      if (error.code === 'ECONNREFUSED') {
        errorContent = 'Backend server is not running. Please start the FastAPI server on port 8000.';
      } else if (error.response) {
        errorContent = `Server error: ${error.response.status} - ${error.response.data?.detail || 'Unknown error'}`;
      } else if (error.request) {
        errorContent = 'No response from server. Please check your network connection and ensure the backend is running.';
      }

      const errorMessage = {
        type: 'bot',
        content: errorContent,
        timestamp: new Date(),
        isError: true
      };
      setMessages(prev => [...prev, errorMessage]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSendMessage();
    }
  };


  const clearChat = () => {
    setMessages([]);
  };

  if (!isOpen) {
    return (
      <div className="chatbot-minimized">
        <button className="reopen-button" onClick={onReopen}>
          <Bot size={24} />
          <span>{config.APP_NAME}</span>
          <Maximize2 size={16} />
        </button>
      </div>
    );
  }

  return (
    <div className="chatbot-overlay">
      <div className="chatbot-container">
        {/* Header */}
        <div className="chatbot-header">
          <div className="chatbot-title">
            <div className="title-icon-wrapper">
              <Bot className="title-icon" />
              <div className="status-indicator"></div>
            </div>
            <div className="title-content">
              <span className="title-text">{config.APP_NAME}</span>
              <span className="title-subtitle">{config.APP_DESCRIPTION}</span>
            </div>
          </div>
          <div className="header-actions">
            {messages.length > 0 && (
              <button className="clear-button" onClick={clearChat} title="Clear conversation">
                <RotateCcw size={16} />
              </button>
            )}
            <button className="minimize-button" onClick={onClose} title="Minimize">
              <Minimize2 size={16} />
            </button>
          </div>
        </div>

        {/* Messages Area */}
        <div className="chatbot-messages">
          {messages.length === 0 ? (
            <div className="welcome-message">
              <div className="welcome-animation">
                <div className="welcome-icon">
                  <Sparkles className="sparkle-icon" />
                </div>
                <h2 className="welcome-title">Welcome to {config.APP_NAME}</h2>
                <p className="welcome-description">
                  I'm your intelligent assistant powered by advanced AI and MCP integration. I can help you with stock information, 
                  data analysis, summaries, and much more. Type your message below to get started!
                </p>
              </div>
            </div>
          ) : (
            <div className="messages-list">
              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`message ${message.type === 'user' ? 'user-message' : 'bot-message'} ${
                    message.isError ? 'error-message' : ''
                  }`}
                >
                  <div className="message-avatar">
                    {message.type === 'user' ? (
                      <User size={16} className="avatar-icon user-avatar" />
                    ) : (
                      <Bot size={16} className="avatar-icon bot-avatar" />
                    )}
                  </div>
                  <div className="message-wrapper">
                    <div className="message-content">
                      <div className="message-text">{message.content}</div>
                      {message.tools_used && message.tools_used.length > 0 && (
                        <div className="tools-used">
                          <Sparkles size={12} />
                          <span>Tools: {message.tools_used.join(', ')}</span>
                        </div>
                      )}
                    </div>
                    <div className="message-timestamp">
                      {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
                    </div>
                  </div>
                </div>
              ))}
              {isLoading && (
                <div className="message bot-message loading-message">
                  <div className="message-avatar">
                    <Bot size={16} className="avatar-icon bot-avatar" />
                  </div>
                  <div className="message-wrapper">
                    <div className="message-content">
                      <div className="typing-indicator">
                        <span></span>
                        <span></span>
                        <span></span>
                      </div>
                      <span className="typing-text">AI is thinking...</span>
                    </div>
                  </div>
                </div>
              )}
              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="chatbot-input-area">
          <div className="input-container">
            <div className="input-wrapper">
              <input
                type="text"
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                onKeyPress={handleKeyPress}
                placeholder="Type your message here..."
                className="chat-input"
                disabled={isLoading}
              />
              <button
                className="send-button"
                onClick={() => handleSendMessage()}
                disabled={isLoading || !inputValue.trim()}
              >
                <Send size={18} />
              </button>
            </div>
          </div>
          <div className="input-footer">
            <div className="ai-indicator">
              <div className="ai-status">
                <div className="status-dot"></div>
                <span>{config.APP_NAME} Online</span>
              </div>
              <div className="powered-by">
                <Sparkles size={12} />
                <span>{config.APP_DESCRIPTION}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Chatbot;
