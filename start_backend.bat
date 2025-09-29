@echo off
echo Starting Azure OpenAI + MCP Chatbot Backend...
echo.

cd backend

echo Activating virtual environment...
call ..\venv\Scripts\activate.bat

echo.
echo Starting FastAPI server on http://localhost:8000
echo Make sure you have configured your .env file with Azure OpenAI credentials
echo.

python main.py
