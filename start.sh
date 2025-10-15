#!/bin/bash
# Start the System Design Generator application

echo "🚀 Starting System Design Generator..."

# Check if Ollama is running
echo "📡 Checking Ollama status..."
if ! pgrep -x "ollama" > /dev/null; then
    echo "⚠️  Ollama is not running. Please start Ollama first:"
    echo "   1. Install Ollama from https://ollama.ai"
    echo "   2. Run: ollama serve"
    echo "   3. Pull a model: ollama pull llama2"
    exit 1
fi

# Start backend in background
echo "🐍 Starting Python backend..."
cd backend
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate
pip install -r requirements.txt

echo "Starting FastAPI server on http://localhost:8000..."
uvicorn main:app --reload &
BACKEND_PID=$!

cd ../

# Start frontend in background  
echo "⚛️  Starting Next.js frontend..."
cd frontend
npm install
echo "Starting Next.js server on http://localhost:3000..."
npm run dev &
FRONTEND_PID=$!

cd ../

echo "✅ Application started successfully!"
echo "🌐 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"
echo "📚 API Docs: http://localhost:8000/docs"
echo ""
echo "Press Ctrl+C to stop all services..."

# Function to cleanup background processes
cleanup() {
    echo ""
    echo "🛑 Stopping services..."
    kill $BACKEND_PID 2>/dev/null
    kill $FRONTEND_PID 2>/dev/null
    echo "✅ Services stopped"
    exit 0
}

# Set trap to catch Ctrl+C
trap cleanup INT

# Wait for background processes
wait