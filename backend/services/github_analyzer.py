import aiohttp
import asyncio
import re
from typing import Dict, Any, Optional, List
import logging
import json
from urllib.parse import urlparse

logger = logging.getLogger(__name__)

class GitHubAnalyzer:
    """Service to analyze GitHub repositories and extract technical information"""
    
    def __init__(self):
        self.base_api_url = "https://api.github.com"
        self.session = None
    
    async def _get_session(self):
        """Get or create aiohttp session"""
        if self.session is None:
            self.session = aiohttp.ClientSession()
        return self.session
    
    def _parse_github_url(self, url: str) -> tuple[str, str]:
        """Extract owner and repo name from GitHub URL"""
        # Handle various GitHub URL formats
        patterns = [
            r'github\.com/([^/]+)/([^/]+?)(?:\.git)?/?$',
            r'github\.com/([^/]+)/([^/]+)/.*'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, url)
            if match:
                return match.group(1), match.group(2)
        
        raise ValueError(f"Invalid GitHub URL format: {url}")
    
    async def _fetch_json(self, url: str) -> Optional[Dict]:
        """Fetch JSON data from GitHub API"""
        session = await self._get_session()
        try:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.json()
                else:
                    logger.warning(f"Failed to fetch {url}: {response.status}")
                    return None
        except Exception as e:
            logger.error(f"Error fetching {url}: {e}")
            return None
    
    async def _fetch_text(self, url: str) -> Optional[str]:
        """Fetch text content from GitHub API"""
        session = await self._get_session()
        try:
            async with session.get(url) as response:
                if response.status == 200:
                    return await response.text()
                else:
                    return None
        except Exception as e:
            logger.error(f"Error fetching text from {url}: {e}")
            return None
    
    async def _get_repository_info(self, owner: str, repo: str) -> Dict[str, Any]:
        """Get basic repository information"""
        url = f"{self.base_api_url}/repos/{owner}/{repo}"
        repo_info = await self._fetch_json(url)
        
        if not repo_info:
            return {}
        
        return {
            "name": repo_info.get("name"),
            "description": repo_info.get("description"),
            "language": repo_info.get("language"),
            "languages_url": repo_info.get("languages_url"),
            "size": repo_info.get("size"),
            "stargazers_count": repo_info.get("stargazers_count"),
            "topics": repo_info.get("topics", []),
            "created_at": repo_info.get("created_at"),
            "updated_at": repo_info.get("updated_at")
        }
    
    async def _get_languages(self, languages_url: str) -> Dict[str, int]:
        """Get programming languages used in the repository"""
        if not languages_url:
            return {}
        
        languages = await self._fetch_json(languages_url)
        return languages or {}
    
    async def _get_file_content(self, owner: str, repo: str, path: str) -> Optional[str]:
        """Get content of a specific file"""
        url = f"{self.base_api_url}/repos/{owner}/{repo}/contents/{path}"
        file_data = await self._fetch_json(url)
        
        if file_data and file_data.get("type") == "file":
            download_url = file_data.get("download_url")
            if download_url:
                return await self._fetch_text(download_url)
        
        return None
    
    async def _analyze_package_json(self, content: str) -> Dict[str, Any]:
        """Analyze package.json for JavaScript/Node.js projects"""
        try:
            data = json.loads(content)
            return {
                "type": "javascript",
                "framework": self._detect_js_framework(data),
                "dependencies": list(data.get("dependencies", {}).keys())[:20],
                "dev_dependencies": list(data.get("devDependencies", {}).keys())[:20],
                "scripts": list(data.get("scripts", {}).keys()),
                "main": data.get("main"),
                "engines": data.get("engines", {})
            }
        except json.JSONDecodeError:
            return {}
    
    async def _analyze_requirements_txt(self, content: str) -> Dict[str, Any]:
        """Analyze requirements.txt for Python projects"""
        lines = content.strip().split('\n')
        dependencies = []
        
        for line in lines:
            line = line.strip()
            if line and not line.startswith('#'):
                # Extract package name (before ==, >=, etc.)
                package = re.split(r'[><=!]', line)[0].strip()
                if package:
                    dependencies.append(package)
        
        return {
            "type": "python",
            "framework": self._detect_python_framework(dependencies),
            "dependencies": dependencies[:20]
        }
    
    async def _analyze_pom_xml(self, content: str) -> Dict[str, Any]:
        """Basic analysis of pom.xml for Java projects"""
        # Simple regex-based analysis
        spring_patterns = [r'spring-boot', r'springframework', r'spring-']
        frameworks = []
        
        for pattern in spring_patterns:
            if re.search(pattern, content, re.IGNORECASE):
                frameworks.append("Spring Boot")
                break
        
        return {
            "type": "java",
            "framework": frameworks[0] if frameworks else "Maven",
            "build_tool": "Maven"
        }
    
    def _detect_js_framework(self, package_data: Dict) -> str:
        """Detect JavaScript framework from package.json"""
        deps = {**package_data.get("dependencies", {}), **package_data.get("devDependencies", {})}
        
        if "next" in deps:
            return "Next.js"
        elif "react" in deps:
            return "React"
        elif "vue" in deps:
            return "Vue.js"
        elif "angular" in deps or "@angular/core" in deps:
            return "Angular"
        elif "express" in deps:
            return "Express.js"
        elif "nestjs" in deps or "@nestjs/core" in deps:
            return "NestJS"
        elif "svelte" in deps:
            return "Svelte"
        else:
            return "JavaScript"
    
    def _detect_python_framework(self, dependencies: List[str]) -> str:
        """Detect Python framework from dependencies"""
        deps_lower = [dep.lower() for dep in dependencies]
        
        if any("django" in dep for dep in deps_lower):
            return "Django"
        elif any("flask" in dep for dep in deps_lower):
            return "Flask"
        elif any("fastapi" in dep for dep in deps_lower):
            return "FastAPI"
        elif any("tornado" in dep for dep in deps_lower):
            return "Tornado"
        elif any("pyramid" in dep for dep in deps_lower):
            return "Pyramid"
        elif any("streamlit" in dep for dep in deps_lower):
            return "Streamlit"
        elif any("gradio" in dep for dep in deps_lower):
            return "Gradio"
        else:
            return "Python"
    
    async def _get_directory_structure(self, owner: str, repo: str) -> Dict[str, Any]:
        """Get basic directory structure and important files"""
        url = f"{self.base_api_url}/repos/{owner}/{repo}/contents"
        contents = await self._fetch_json(url)
        
        if not contents:
            return {}
        
        structure = {
            "files": [],
            "directories": [],
            "config_files": [],
            "has_dockerfile": False,
            "has_docker_compose": False,
            "has_kubernetes": False
        }
        
        for item in contents:
            name = item.get("name", "")
            item_type = item.get("type", "")
            
            if item_type == "file":
                structure["files"].append(name)
                
                # Check for important config files
                if name.lower() in [
                    "dockerfile", "docker-compose.yml", "docker-compose.yaml",
                    "package.json", "requirements.txt", "pom.xml", "build.gradle",
                    "makefile", "cmake", ".env", "config.yaml", "config.json"
                ]:
                    structure["config_files"].append(name)
                
                if name.lower() == "dockerfile":
                    structure["has_dockerfile"] = True
                elif name.lower() in ["docker-compose.yml", "docker-compose.yaml"]:
                    structure["has_docker_compose"] = True
                    
            elif item_type == "dir":
                structure["directories"].append(name)
                
                if name.lower() in ["k8s", "kubernetes", "kube"]:
                    structure["has_kubernetes"] = True
        
        return structure
    
    async def analyze_repository(self, github_url: str) -> Dict[str, Any]:
        """
        Main method to analyze a GitHub repository
        Returns comprehensive analysis of the repository
        """
        try:
            # Parse GitHub URL
            owner, repo = self._parse_github_url(github_url)
            logger.info(f"Analyzing repository: {owner}/{repo}")
            
            # Gather all data concurrently
            repo_info_task = self._get_repository_info(owner, repo)
            structure_task = self._get_directory_structure(owner, repo)
            
            repo_info, structure = await asyncio.gather(
                repo_info_task, structure_task, return_exceptions=True
            )
            
            if isinstance(repo_info, Exception):
                logger.error(f"Failed to get repo info: {repo_info}")
                repo_info = {}
            
            if isinstance(structure, Exception):
                logger.error(f"Failed to get structure: {structure}")
                structure = {}
            
            # Get languages
            languages = {}
            if repo_info.get("languages_url"):
                languages = await self._get_languages(repo_info["languages_url"])
            
            # Analyze specific files
            analysis_results = {}
            
            # Check for package.json (JavaScript/Node.js)
            if "package.json" in structure.get("files", []):
                package_content = await self._get_file_content(owner, repo, "package.json")
                if package_content:
                    analysis_results["package_analysis"] = await self._analyze_package_json(package_content)
            
            # Check for requirements.txt (Python)
            if "requirements.txt" in structure.get("files", []):
                req_content = await self._get_file_content(owner, repo, "requirements.txt")
                if req_content:
                    analysis_results["requirements_analysis"] = await self._analyze_requirements_txt(req_content)
            
            # Check for pom.xml (Java/Maven)
            if "pom.xml" in structure.get("files", []):
                pom_content = await self._get_file_content(owner, repo, "pom.xml")
                if pom_content:
                    analysis_results["maven_analysis"] = await self._analyze_pom_xml(pom_content)
            
            # Get README content
            readme_content = None
            for readme_name in ["README.md", "README.rst", "README.txt", "readme.md"]:
                if readme_name in structure.get("files", []):
                    readme_content = await self._get_file_content(owner, repo, readme_name)
                    if readme_content:
                        break
            
            # Compile final analysis
            analysis = {
                "repository": repo_info,
                "languages": languages,
                "structure": structure,
                "tech_analysis": analysis_results,
                "readme_content": readme_content[:2000] if readme_content else None,  # Limit README length
                "github_url": github_url,
                "analyzed_at": asyncio.get_event_loop().time()
            }
            
            logger.info(f"Analysis completed for {owner}/{repo}")
            return analysis
            
        except Exception as e:
            logger.error(f"Failed to analyze repository: {e}")
            raise e
    
    async def close(self):
        """Close the aiohttp session"""
        if self.session:
            await self.session.close()