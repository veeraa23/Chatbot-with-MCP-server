"""Pydantic models for request/response schemas."""
from pydantic import BaseModel
from typing import List, Optional, Dict, Any

class ChatMessage(BaseModel):
    """Model for a single chat message."""
    role: str  # "user", "assistant", "system"
    content: str
    timestamp: Optional[str] = None

class ChatRequest(BaseModel):
    """Model for incoming chat requests."""
    message: str
    session_id: Optional[str] = "default"

class ChatResponse(BaseModel):
    """Model for chat responses."""
    message: str
    session_id: str
    model_used: Optional[str] = None
    tools_used: Optional[List[str]] = []

class StockRequest(BaseModel):
    """Model for stock price requests."""
    symbol: str
    period: Optional[str] = "1d"  # 1d, 5d, 1mo, 3mo, 6mo, 1y, 2y, 5y, 10y, ytd, max

class StockResponse(BaseModel):
    """Model for stock price responses."""
    symbol: str
    current_price: float
    change: float
    change_percent: float
    currency: str
    last_updated: str
    market_status: str
