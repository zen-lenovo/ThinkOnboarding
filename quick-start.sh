#!/bin/bash

echo "🚀 Starting System Design Generator (Cross-Platform)"

# Check if we're on Windows
if [[ "$OSTYPE" == "msys" || "$OSTYPE" == "win32" || "$OSTYPE" == "cygwin" ]]; then
    echo "🪟 Windows detected - using batch files"
    
    # Start backend
    echo "🐍 Starting Backend Server..."
    cd backend
    start "" cmd /k "python main.py"
    cd ..
    
    # Start frontend  
    echo "⚛️ Starting Frontend Server..."
    cd frontend
    start "" cmd /k "npm run dev"
    cd ..
    
else
    echo "🐧 Unix-like system detected"
    
    # Start backend
    echo "🐍 Starting Backend Server..."
    cd backend
    python main.py &
    cd ..
    
    # Start frontend
    echo "⚛️ Starting Frontend Server..."
    cd frontend
    npm run dev &
    cd ..
fi

echo ""
echo "✅ Servers starting..."
echo "🌐 Frontend: http://localhost:3000"
echo "🔧 Backend API: http://localhost:8000"  
echo "📚 API Docs: http://localhost:8000/docs"
echo "🧪 Test Simple: http://localhost:8000/test-simple"
echo ""
echo "⏳ Please wait 10-15 seconds for servers to fully start"
echo "🤖 Make sure Ollama is running: ollama serve"