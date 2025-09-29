"""
Stock Price MCP Server using FastMCP
Following the official langchain-mcp-adapters examples
"""
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server (as shown in the documentation)
mcp = FastMCP("StockPriceServer")

# Enhanced stock data with more realistic prices and metadata
import random
from datetime import datetime

def get_mock_price(base_price: float) -> dict:
    """Generate realistic mock stock data with price variations"""
    variation = random.uniform(-0.05, 0.05)  # ±5% variation
    current_price = round(base_price * (1 + variation), 2)
    change = round(current_price - base_price, 2)
    change_percent = round((change / base_price) * 100, 2)
    
    return {
        "price": current_price,
        "change": change,
        "change_percent": change_percent,
        "last_updated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "market_status": "OPEN" if 9 <= datetime.now().hour <= 16 else "CLOSED"
    }

STOCK_DATA = {
    "microsoft": {
        "symbol": "MSFT",
        "name": "Microsoft Corporation",
        "base_price": 415.50,
        "currency": "USD",
        "sector": "Technology"
    },
    "amazon": {
        "symbol": "AMZN", 
        "name": "Amazon.com Inc.",
        "base_price": 178.25,
        "currency": "USD",
        "sector": "Consumer Discretionary"
    },
    "google": {
        "symbol": "GOOGL",
        "name": "Alphabet Inc. (Google)",
        "base_price": 172.85,
        "currency": "USD", 
        "sector": "Technology"
    },
    "apple": {
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "base_price": 229.87,
        "currency": "USD",
        "sector": "Technology"
    }
}

@mcp.tool()
def get_stock_price(company: str) -> str:
    """Get current stock price for a company (microsoft, amazon, google, apple)"""
    company_lower = company.lower().strip()
    
    if company_lower in STOCK_DATA:
        stock_info = STOCK_DATA[company_lower]
        price_data = get_mock_price(stock_info["base_price"])
        
        return f"""
{stock_info['name']} ({stock_info['symbol']})
Current Price: ${price_data['price']} {stock_info['currency']}
Change: ${price_data['change']} ({price_data['change_percent']:+.2f}%)
Market Status: {price_data['market_status']}
Sector: {stock_info['sector']}
Last Updated: {price_data['last_updated']}
        """.strip()
    else:
        available = ", ".join(STOCK_DATA.keys())
        return f"Stock price not available for '{company}'. Available companies: {available}"

@mcp.tool()
def list_available_stocks() -> str:
    """List all available stock symbols"""
    stocks_info = []
    for key, stock in STOCK_DATA.items():
        stocks_info.append(f"{stock['name']} ({stock['symbol']}) - {stock['sector']}")
    
    return f"Available stocks for price lookup:\n" + "\n".join(stocks_info)

@mcp.tool()
def get_market_summary() -> str:
    """Get a summary of all tracked stocks"""
    summary = ["📊 Market Summary:"]
    
    for company_key, stock_info in STOCK_DATA.items():
        price_data = get_mock_price(stock_info["base_price"])
        trend = "📈" if price_data["change"] >= 0 else "📉"
        
        summary.append(
            f"{trend} {stock_info['symbol']}: ${price_data['price']} "
            f"({price_data['change_percent']:+.2f}%)"
        )
    
    return "\n".join(summary)

if __name__ == "__main__":
    # Use stdio transport as recommended in the documentation
    mcp.run(transport="stdio")
