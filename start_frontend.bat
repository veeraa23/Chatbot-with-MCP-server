@echo off
echo Starting React Frontend...
echo.

cd frontend

echo Installing dependencies (if needed)...
call npm install

echo.
echo Starting React development server on http://localhost:3000
echo.

call npm start
