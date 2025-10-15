from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import asyncio
from typing import Optional, Dict, Any
import logging

from services.github_analyzer import GitHubAnalyzer
from services.ai_analyzer import AIAnalyzer
from services.diagram_generator import DiagramGenerator

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="System Design Generator API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
github_analyzer = GitHubAnalyzer()
ai_analyzer = AIAnalyzer()
diagram_generator = DiagramGenerator()

class GitHubUrlRequest(BaseModel):
    url: str

class AnalysisResponse(BaseModel):
    success: bool
    message: str
    analysis: Optional[Dict[str, Any]] = None
    diagram: Optional[str] = None

@app.get("/")
async def root():
    """Health check endpoint"""
    return {"message": "System Design Generator API is running"}

@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_repository(request: GitHubUrlRequest):
    """
    Analyze a GitHub repository and generate a system design diagram
    """
    try:
        logger.info(f"Starting analysis for: {request.url}")
        
        # Step 1: Analyze GitHub repository
        logger.info("Analyzing GitHub repository...")
        repo_data = await github_analyzer.analyze_repository(request.url)
        
        if not repo_data:
            raise HTTPException(status_code=400, detail="Failed to analyze repository")
        
        # Step 2: Generate AI insights (with progress logging)
        logger.info("Generating AI insights... This may take 30-60 seconds.")
        ai_analysis = await ai_analyzer.analyze_repository_data(repo_data)
        
        # Step 3: Generate diagram
        logger.info("Generating system design diagram...")
        diagram_code = diagram_generator.generate_mermaid_diagram(ai_analysis)
        
        # Log successful completion
        logger.info("✅ Analysis completed successfully!")
        logger.info(f"Generated diagram with {len(diagram_code)} characters")
        
        return AnalysisResponse(
            success=True,
            message="Analysis completed successfully",
            analysis=ai_analysis,
            diagram=diagram_code
        )
        
    except Exception as e:
        logger.error(f"❌ Analysis failed: {str(e)}")
        return AnalysisResponse(
            success=False,
            message=f"Analysis failed: {str(e)}"
        )

@app.get("/health")
async def health_check():
    """Extended health check with service status"""
    try:
        # Check if Ollama is available
        ollama_status = await ai_analyzer.check_ollama_status()
        
        return {
            "status": "healthy",
            "services": {
                "api": "running",
                "ollama": "available" if ollama_status else "unavailable", 
                "github_analyzer": "ready",
                "diagram_generator": "ready"
            },
            "info": {
                "expected_analysis_time": "30-60 seconds",
                "ollama_model": ai_analyzer.model_name,
                "supported_repos": ["JavaScript/Node.js", "Python", "Java", "Any GitHub repo"]
            }
        }
    except Exception as e:
        return {
            "status": "degraded",
            "error": str(e)
        }

@app.get("/test-simple")
async def test_simple_diagram():
    """Test endpoint that returns a simple diagram"""
    simple_diagram = '''graph TD
    A[Frontend] --> B[Backend]
    B --> C[Database]
    
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:2px
    '''
    
    return {
        "success": True,
        "message": "Simple test diagram generated",
        "diagram": simple_diagram,
        "analysis": {
            "architecture_type": "simple_test",
            "tech_stack": {"frontend": ["Test"], "backend": ["Test"], "database": ["Test"]},
            "system_components": [{"name": "Test Component", "type": "test"}]
        }
    }

@app.get("/test-generator")
async def test_diagram_generator():
    """Test the actual diagram generator with sample data"""
    sample_analysis = {
        "architecture_type": "monolith",
        "tech_stack": {
            "frontend": ["React", "TypeScript"],
            "backend": ["Python", "FastAPI"],
            "database": ["PostgreSQL"],
            "infrastructure": ["Docker"]
        },
        "system_components": [
            {"name": "Web Frontend", "type": "frontend", "technology": "React", "description": "User interface"},
            {"name": "API Server", "type": "backend", "technology": "FastAPI", "description": "REST API"},
            {"name": "Database", "type": "database", "technology": "PostgreSQL", "description": "Data storage"}
        ],
        "integration_points": ["GitHub API", "Ollama AI"],
        "complexity_level": "medium"
    }
    
    try:
        diagram = diagram_generator.generate_mermaid_diagram(sample_analysis)
        return {
            "success": True,
            "message": "Diagram generator test completed",
            "diagram": diagram,
            "analysis": sample_analysis
        }
    except Exception as e:
        return {
            "success": False,
            "message": f"Diagram generator test failed: {str(e)}",
            "analysis": sample_analysis
        }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)