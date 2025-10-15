import aiohttp
import asyncio
import json
import logging
from typing import Dict, Any, Optional
import ollama

logger = logging.getLogger(__name__)

class AIAnalyzer:
    """Service to analyze repository data using local AI (Ollama)"""
    
    def __init__(self, model_name: str = "llama2"):
        self.model_name = model_name
        self.client = ollama.Client()
    
    async def check_ollama_status(self) -> bool:
        """Check if Ollama is running and the model is available"""
        try:
            # Try to list models to check if Ollama is running
            models = self.client.list()
            available_models = [model['name'] for model in models.get('models', [])]
            
            if self.model_name not in available_models and f"{self.model_name}:latest" not in available_models:
                logger.warning(f"Model {self.model_name} not found. Available models: {available_models}")
                # Try to pull the model
                try:
                    logger.info(f"Pulling model {self.model_name}...")
                    self.client.pull(self.model_name)
                    logger.info(f"Successfully pulled model {self.model_name}")
                except Exception as e:
                    logger.error(f"Failed to pull model {self.model_name}: {e}")
                    return False
            
            return True
        except Exception as e:
            logger.error(f"Ollama not available: {e}")
            return False
    
    def _create_analysis_prompt(self, repo_data: Dict[str, Any]) -> str:
        """Create a structured prompt for repository analysis"""
        
        # Extract key information
        repo_info = repo_data.get("repository", {})
        languages = repo_data.get("languages", {})
        structure = repo_data.get("structure", {})
        tech_analysis = repo_data.get("tech_analysis", {})
        readme = repo_data.get("readme_content", "")
        
        # Build the prompt
        prompt = f"""
You are a senior software architect. Analyze this GitHub repository and provide a comprehensive system design analysis.

REPOSITORY INFORMATION:
- Name: {repo_info.get('name', 'Unknown')}
- Description: {repo_info.get('description', 'No description')}
- Primary Language: {repo_info.get('language', 'Unknown')}
- Size: {repo_info.get('size', 0)} KB
- Topics: {', '.join(repo_info.get('topics', []))}

PROGRAMMING LANGUAGES (by bytes):
{json.dumps(languages, indent=2) if languages else 'No language data'}

DIRECTORY STRUCTURE:
- Files: {', '.join(structure.get('files', [])[:10])}
- Directories: {', '.join(structure.get('directories', [])[:10])}
- Has Dockerfile: {structure.get('has_dockerfile', False)}
- Has Docker Compose: {structure.get('has_docker_compose', False)}
- Has Kubernetes: {structure.get('has_kubernetes', False)}

TECHNICAL ANALYSIS:
{json.dumps(tech_analysis, indent=2) if tech_analysis else 'No technical analysis available'}

README EXCERPT:
{readme[:1000] if readme else 'No README available'}

ANALYSIS REQUIREMENTS:
Please provide a JSON response with the following structure:

{{
  "architecture_type": "monolith|microservices|serverless|mobile|desktop|library",
  "deployment_strategy": "description of deployment approach",
  "tech_stack": {{
    "frontend": ["list of frontend technologies"],
    "backend": ["list of backend technologies"],
    "database": ["list of database technologies"],
    "infrastructure": ["list of infrastructure/cloud services"],
    "tools": ["list of development tools"]
  }},
  "system_components": [
    {{
      "name": "component name",
      "type": "frontend|backend|database|service|tool",
      "description": "brief description",
      "technology": "main technology used"
    }}
  ],
  "architecture_patterns": ["list of architectural patterns identified"],
  "scalability_considerations": "analysis of scalability approach",
  "security_features": "identified security measures",
  "integration_points": ["external services and APIs"],
  "complexity_level": "low|medium|high",
  "recommended_cloud_services": {{
    "compute": "recommended compute services",
    "storage": "recommended storage services",
    "networking": "recommended networking setup",
    "monitoring": "recommended monitoring tools"
  }}
}}

Focus on identifying the high-level architecture, main components, and how they interact. Be specific about technologies but avoid over-complicating simple projects.
"""
        
        return prompt
    
    def _parse_ai_response(self, response_text: str) -> Dict[str, Any]:
        """Parse and validate the AI response"""
        try:
            # Extract JSON from the response
            json_start = response_text.find('{')
            json_end = response_text.rfind('}') + 1
            
            if json_start == -1 or json_end == 0:
                raise ValueError("No JSON found in response")
            
            json_str = response_text[json_start:json_end]
            result = json.loads(json_str)
            
            # Validate required fields and provide defaults
            default_response = {
                "architecture_type": "unknown",
                "deployment_strategy": "Not determined",
                "tech_stack": {
                    "frontend": [],
                    "backend": [],
                    "database": [],
                    "infrastructure": [],
                    "tools": []
                },
                "system_components": [],
                "architecture_patterns": [],
                "scalability_considerations": "Not analyzed",
                "security_features": "Not analyzed",
                "integration_points": [],
                "complexity_level": "medium",
                "recommended_cloud_services": {
                    "compute": "Container service (e.g., Docker, Kubernetes)",
                    "storage": "Object storage and managed database",
                    "networking": "Load balancer and CDN",
                    "monitoring": "Application monitoring and logging"
                }
            }
            
            # Merge with defaults
            for key, value in default_response.items():
                if key not in result:
                    result[key] = value
                elif isinstance(value, dict) and isinstance(result[key], dict):
                    for subkey, subvalue in value.items():
                        if subkey not in result[key]:
                            result[key][subkey] = subvalue
            
            return result
            
        except Exception as e:
            logger.error(f"Failed to parse AI response: {e}")
            # Return a basic fallback analysis
            return self._create_fallback_analysis()
    
    def _create_fallback_analysis(self) -> Dict[str, Any]:
        """Create a fallback analysis when AI analysis fails"""
        return {
            "architecture_type": "unknown",
            "deployment_strategy": "Standard web application deployment",
            "tech_stack": {
                "frontend": ["Web Browser"],
                "backend": ["Application Server"],
                "database": ["Database"],
                "infrastructure": ["Cloud Platform"],
                "tools": ["Version Control"]
            },
            "system_components": [
                {
                    "name": "Frontend",
                    "type": "frontend",
                    "description": "User interface layer",
                    "technology": "Web Technologies"
                },
                {
                    "name": "Backend",
                    "type": "backend", 
                    "description": "Application logic layer",
                    "technology": "Server Framework"
                },
                {
                    "name": "Database",
                    "type": "database",
                    "description": "Data persistence layer",
                    "technology": "Database System"
                }
            ],
            "architecture_patterns": ["Layered Architecture"],
            "scalability_considerations": "Consider horizontal scaling and caching",
            "security_features": "Standard authentication and authorization",
            "integration_points": ["External APIs"],
            "complexity_level": "medium",
            "recommended_cloud_services": {
                "compute": "Container orchestration platform",
                "storage": "Cloud storage and managed database",
                "networking": "Load balancer and API gateway",
                "monitoring": "Application performance monitoring"
            },
            "analysis_note": "Fallback analysis used due to AI processing error"
        }
    
    def _enhance_with_heuristics(self, ai_analysis: Dict[str, Any], repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """Enhance AI analysis with rule-based heuristics"""
        
        # Get repository information
        languages = repo_data.get("languages", {})
        structure = repo_data.get("structure", {})
        tech_analysis = repo_data.get("tech_analysis", {})
        
        # Enhance tech stack based on detected technologies
        if "package_analysis" in tech_analysis:
            package_info = tech_analysis["package_analysis"]
            framework = package_info.get("framework", "")
            
            if framework in ["React", "Next.js", "Vue.js", "Angular"]:
                if framework not in ai_analysis["tech_stack"]["frontend"]:
                    ai_analysis["tech_stack"]["frontend"].append(framework)
            
            if "express" in package_info.get("dependencies", []):
                if "Express.js" not in ai_analysis["tech_stack"]["backend"]:
                    ai_analysis["tech_stack"]["backend"].append("Express.js")
        
        if "requirements_analysis" in tech_analysis:
            req_info = tech_analysis["requirements_analysis"]
            framework = req_info.get("framework", "")
            
            if framework in ["Django", "Flask", "FastAPI"]:
                if framework not in ai_analysis["tech_stack"]["backend"]:
                    ai_analysis["tech_stack"]["backend"].append(framework)
        
        # Enhance based on file structure
        if structure.get("has_dockerfile"):
            if "Docker" not in ai_analysis["tech_stack"]["infrastructure"]:
                ai_analysis["tech_stack"]["infrastructure"].append("Docker")
        
        if structure.get("has_docker_compose"):
            if "Docker Compose" not in ai_analysis["tech_stack"]["infrastructure"]:
                ai_analysis["tech_stack"]["infrastructure"].append("Docker Compose")
        
        if structure.get("has_kubernetes"):
            if "Kubernetes" not in ai_analysis["tech_stack"]["infrastructure"]:
                ai_analysis["tech_stack"]["infrastructure"].append("Kubernetes")
        
        # Determine architecture type based on structure
        if len(structure.get("directories", [])) > 10 or structure.get("has_kubernetes"):
            if ai_analysis["architecture_type"] == "unknown":
                ai_analysis["architecture_type"] = "microservices"
        elif any(lang in languages for lang in ["JavaScript", "TypeScript", "Python", "Java"]):
            if ai_analysis["architecture_type"] == "unknown":
                ai_analysis["architecture_type"] = "monolith"
        
        return ai_analysis
    
    async def analyze_repository_data(self, repo_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze repository data using local AI and return structured insights
        """
        try:
            # Check if Ollama is available
            if not await self.check_ollama_status():
                logger.warning("Ollama not available, using fallback analysis")
                fallback = self._create_fallback_analysis()
                return self._enhance_with_heuristics(fallback, repo_data)
            
            # Create analysis prompt
            prompt = self._create_analysis_prompt(repo_data)
            
            logger.info("Sending analysis request to Ollama...")
            
            # Generate response using Ollama
            response = self.client.generate(
                model=self.model_name,
                prompt=prompt,
                options={
                    "temperature": 0.3,  # Lower temperature for more consistent analysis
                    "top_p": 0.9,
                    "num_predict": 2000  # Limit response length
                }
            )
            
            response_text = response.get('response', '')
            
            if not response_text:
                logger.error("Empty response from Ollama")
                fallback = self._create_fallback_analysis()
                return self._enhance_with_heuristics(fallback, repo_data)
            
            logger.info("Parsing AI response...")
            
            # Parse the AI response
            ai_analysis = self._parse_ai_response(response_text)
            
            # Enhance with heuristic analysis
            enhanced_analysis = self._enhance_with_heuristics(ai_analysis, repo_data)
            
            logger.info("AI analysis completed successfully")
            return enhanced_analysis
            
        except Exception as e:
            logger.error(f"AI analysis failed: {e}")
            # Return enhanced fallback analysis
            fallback = self._create_fallback_analysis()
            return self._enhance_with_heuristics(fallback, repo_data)