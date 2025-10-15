# System Design Generator POC

A proof-of-concept application that analyzes GitHub repositories and generates system design diagrams using local AI.

## 🌟 Features

- 📊 **GitHub Repository Analysis**: Automatically analyzes repository structure and dependencies
- 🤖 **Local AI Integration**: Uses Ollama for privacy-focused analysis
- 📈 **System Design Generation**: Creates high-level architecture diagrams
- 🎨 **Interactive Visualization**: Modern web interface with Mermaid diagrams
- 🔒 **Privacy-First**: All processing happens locally
- 🔄 **Multiple Diagram Types**: Architecture, deployment, and tech stack views
- 📱 **Responsive Design**: Works on desktop and mobile

## 🛠 Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **Ollama**: Local AI model execution (llama2)
- **GitHub API**: Repository analysis
- **Pydantic**: Data validation
- **aiohttp**: Async HTTP client

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type safety
- **Tailwind CSS**: Utility-first styling
- **Mermaid.js**: Interactive diagram rendering
- **Lucide React**: Beautiful icons

## 🚀 Quick Start

### Prerequisites
- **Python 3.8+**
- **Node.js 16+**
- **Ollama** installed locally

### Option 1: Automated Setup (Recommended)

**Windows:**
```bash
# Run the automated setup script
start.bat
```

**macOS/Linux:**
```bash
# Make script executable and run
chmod +x start.sh
./start.sh
```

### Option 2: Manual Setup

#### 1. Install Ollama
```bash
# Install Ollama from https://ollama.ai
# Then pull the required model
ollama pull llama2
ollama serve
```

#### 2. Backend Setup
```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
uvicorn main:app --reload
```

#### 3. Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

## 🎯 Usage

1. **Start Services**: Use `start.bat` (Windows) or `start.sh` (Unix)
2. **Open Browser**: Navigate to http://localhost:3000
3. **Enter GitHub URL**: Paste any public GitHub repository URL
4. **Analyze**: Click "Analyze Repository" and wait for processing
5. **View Results**: Explore the generated system design diagrams

### 📝 Example URLs to Try
- `https://github.com/microsoft/vscode` - Complex Electron application
- `https://github.com/facebook/react` - JavaScript library
- `https://github.com/django/django` - Python web framework
- `https://github.com/kubernetes/kubernetes` - Go-based container orchestration

## 📊 What You'll Get

### Analysis Results
- **Architecture Type**: Monolith, microservices, serverless, etc.
- **Technology Stack**: Frontend, backend, database, infrastructure
- **System Components**: Detailed breakdown of application parts
- **Complexity Assessment**: Low, medium, or high complexity rating
- **Security & Scalability**: Insights into architecture patterns

### Diagram Types
1. **Architecture Diagram**: High-level system components and relationships
2. **Deployment Diagram**: Infrastructure and deployment strategy
3. **Technology Stack**: Visual representation of tech choices

## 🏗 System Architecture

```
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Frontend  │───▶│  FastAPI    │───▶│   GitHub    │───▶│   Ollama    │
│  (Next.js)  │    │   Server    │    │  Analyzer   │    │  (llama2)   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
                            │                                      │
                            ▼                                      ▼
┌─────────────┐    ┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│   Browser   │◀───│  Mermaid.js │◀───│   Diagram   │◀───│ AI Analysis │
│  Rendering  │    │   Renderer  │    │  Generator  │    │   Results   │
└─────────────┘    └─────────────┘    └─────────────┘    └─────────────┘
```

## 🔧 API Endpoints

- `GET /` - Health check
- `POST /analyze` - Analyze GitHub repository
- `GET /health` - Extended health check with service status

## 📁 Project Structure

```
system-design-generator/
├── backend/
│   ├── services/
│   │   ├── github_analyzer.py    # Repository analysis
│   │   ├── ai_analyzer.py        # AI integration
│   │   └── diagram_generator.py  # Mermaid diagram generation
│   ├── main.py                   # FastAPI application
│   └── requirements.txt          # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── pages/
│   │   │   └── index.tsx         # Main application page
│   │   └── components/
│   │       ├── GitHubUrlInput.tsx
│   │       ├── AnalysisResults.tsx
│   │       └── DiagramViewer.tsx
│   ├── package.json              # Node.js dependencies
│   └── tailwind.config.js        # Styling configuration
├── start.bat                     # Windows startup script
├── start.sh                      # Unix startup script
└── README.md                     # This file
```

## 🐛 Troubleshooting

### Common Issues

**Ollama not found:**
```bash
# Install Ollama
curl -fsSL https://ollama.ai/install.sh | sh
ollama pull llama2
ollama serve
```

**Backend errors:**
```bash
# Check Python version
python --version  # Should be 3.8+

# Reinstall dependencies
cd backend
pip install -r requirements.txt --force-reinstall
```

**Frontend build errors:**
```bash
# Clear cache and reinstall
cd frontend
rm -rf node_modules package-lock.json
npm install
```

**Port conflicts:**
- Backend runs on port 8000
- Frontend runs on port 3000
- Ollama runs on port 11434

## 🤝 Contributing

This is a POC built for demonstration purposes. Feel free to:

1. **Fork** the repository
2. **Create** a feature branch
3. **Submit** a pull request

### Ideas for Enhancement
- Support for private repositories (with authentication)
- Multiple AI model support (GPT, Claude, etc.)
- Export to different diagram formats
- Database integration for caching analyses
- Real-time collaboration features

## 📜 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- **Ollama** - Local AI model execution
- **Mermaid.js** - Diagram rendering
- **GitHub API** - Repository data
- **FastAPI** - Python web framework
- **Next.js** - React framework# ThinkOnboarding
# ThinkOnboarding
