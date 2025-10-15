@echo off
REM Start the System Design Generator application (Windows version)

echo 🚀 Starting System Design Generator...

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

REM Check if Node.js is available
node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js is not installed or not in PATH
    echo Please install Node.js 16+ from https://nodejs.org
    pause
    exit /b 1
)

echo 📡 Note: Make sure Ollama is running before using the application
echo    1. Install Ollama from https://ollama.ai
echo    2. Run: ollama serve
echo    3. Pull a model: ollama pull llama2
echo.

REM Start backend
echo 🐍 Starting Python backend...
cd backend
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment and install dependencies
call venv\Scripts\activate.bat
pip install -r requirements.txt

echo Starting FastAPI server on http://localhost:8000...
start "Backend Server" cmd /k "uvicorn main:app --reload"

cd ..

REM Start frontend
echo ⚛️ Starting Next.js frontend...
cd frontend
call npm install
echo Starting Next.js server on http://localhost:3000...
start "Frontend Server" cmd /k "npm run dev"

cd ..

echo.
echo ✅ Application started successfully!
echo 🌐 Frontend: http://localhost:3000
echo 🔧 Backend API: http://localhost:8000  
echo 📚 API Docs: http://localhost:8000/docs
echo.
echo Both servers are running in separate windows.
echo Close the server windows to stop the application.
pause