import logging
from typing import Dict, Any, List

logger = logging.getLogger(__name__)

class DiagramGenerator:
    """Service to generate Mermaid.js system design diagrams"""
    
    def __init__(self):
        self.diagram_themes = {
            "default": "%%{init: {'theme':'default'}}%%",
            "dark": "%%{init: {'theme':'dark'}}%%",
            "forest": "%%{init: {'theme':'forest'}}%%"
        }
    
    def _sanitize_node_name(self, name: str) -> str:
        """Sanitize node names for Mermaid compatibility"""
        # Replace spaces and special characters with underscores
        import re
        sanitized = re.sub(r'[^a-zA-Z0-9_]', '_', name)
        # Ensure it doesn't start with a number
        if sanitized and sanitized[0].isdigit():
            sanitized = f"_{sanitized}"
        return sanitized or "unknown"
    
    def _generate_architecture_diagram(self, analysis: Dict[str, Any]) -> str:
        """Generate a high-level architecture diagram"""
        
        components = analysis.get("system_components", [])
        tech_stack = analysis.get("tech_stack", {})
        architecture_type = analysis.get("architecture_type", "monolith")
        
        diagram_lines = [
            "graph TD",
            "    %% System Design Architecture Diagram",
            ""
        ]
        
        # Define component nodes
        frontend_components = [comp for comp in components if comp.get("type") == "frontend"]
        backend_components = [comp for comp in components if comp.get("type") == "backend"]
        database_components = [comp for comp in components if comp.get("type") == "database"]
        service_components = [comp for comp in components if comp.get("type") == "service"]
        
        # Add nodes with styling
        if frontend_components:
            diagram_lines.append("    %% Frontend Layer")
            for comp in frontend_components:
                node_id = self._sanitize_node_name(comp["name"])
                tech = comp.get("technology", "")
                diagram_lines.append(f"    {node_id}[{comp['name']}<br/>{tech}]")
            diagram_lines.append("")
        
        if backend_components:
            diagram_lines.append("    %% Backend Layer")
            for comp in backend_components:
                node_id = self._sanitize_node_name(comp["name"])
                tech = comp.get("technology", "")
                diagram_lines.append(f"    {node_id}[{comp['name']}<br/>{tech}]")
            diagram_lines.append("")
        
        if service_components:
            diagram_lines.append("    %% Services Layer")
            for comp in service_components:
                node_id = self._sanitize_node_name(comp["name"])
                tech = comp.get("technology", "")
                diagram_lines.append(f"    {node_id}[{comp['name']}<br/>{tech}]")
            diagram_lines.append("")
        
        if database_components:
            diagram_lines.append("    %% Data Layer")
            for comp in database_components:
                node_id = self._sanitize_node_name(comp["name"])
                tech = comp.get("technology", "")
                diagram_lines.append(f"    {node_id}[(Database<br/>{tech})]")
            diagram_lines.append("")
        
        # Add external services if any
        integration_points = analysis.get("integration_points", [])
        if integration_points:
            diagram_lines.append("    %% External Services")
            for i, service in enumerate(integration_points[:3]):  # Limit to 3 external services
                service_id = f"ext_{i+1}"
                diagram_lines.append(f"    {service_id}[{service}]")
            diagram_lines.append("")
        
        # Add connections based on typical architecture patterns
        diagram_lines.append("    %% Connections")
        
        # Frontend to Backend connections
        for frontend in frontend_components:
            frontend_id = self._sanitize_node_name(frontend["name"])
            for backend in backend_components:
                backend_id = self._sanitize_node_name(backend["name"])
                diagram_lines.append(f"    {frontend_id} --> {backend_id}")
        
        # Backend to Database connections
        for backend in backend_components:
            backend_id = self._sanitize_node_name(backend["name"])
            for database in database_components:
                database_id = self._sanitize_node_name(database["name"])
                diagram_lines.append(f"    {backend_id} --> {database_id}")
        
        # Backend to Services connections
        for backend in backend_components:
            backend_id = self._sanitize_node_name(backend["name"])
            for service in service_components:
                service_id = self._sanitize_node_name(service["name"])
                diagram_lines.append(f"    {backend_id} --> {service_id}")
        
        # External service connections (from backend)
        if integration_points and backend_components:
            for i, _ in enumerate(integration_points[:3]):
                service_id = f"ext_{i+1}"
                for backend in backend_components[:1]:  # Connect to first backend component
                    backend_id = self._sanitize_node_name(backend["name"])
                    diagram_lines.append(f"    {backend_id} -.-> {service_id}")
        
        diagram_lines.append("")
        
        # Add styling
        diagram_lines.extend([
            "    %% Styling",
            "    classDef frontend fill:#e1f5fe,stroke:#0277bd,stroke-width:2px",
            "    classDef backend fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px", 
            "    classDef database fill:#e8f5e8,stroke:#388e3c,stroke-width:2px",
            "    classDef service fill:#fff3e0,stroke:#f57c00,stroke-width:2px",
            "    classDef external fill:#fce4ec,stroke:#c2185b,stroke-width:2px"
        ])
        
        # Apply classes to nodes
        for comp in frontend_components:
            node_id = self._sanitize_node_name(comp["name"])
            diagram_lines.append(f"    class {node_id} frontend")
            
        for comp in backend_components:
            node_id = self._sanitize_node_name(comp["name"])
            diagram_lines.append(f"    class {node_id} backend")
            
        for comp in database_components:
            node_id = self._sanitize_node_name(comp["name"])
            diagram_lines.append(f"    class {node_id} database")
            
        for comp in service_components:
            node_id = self._sanitize_node_name(comp["name"])
            diagram_lines.append(f"    class {node_id} service")
        
        # Style external services
        for i, _ in enumerate(integration_points[:3]):
            service_id = f"ext_{i+1}"
            diagram_lines.append(f"    class {service_id} external")
        
        return "\n".join(diagram_lines)
    
    def _generate_deployment_diagram(self, analysis: Dict[str, Any]) -> str:
        """Generate a deployment/infrastructure diagram"""
        
        cloud_services = analysis.get("recommended_cloud_services", {})
        has_docker = "Docker" in str(analysis.get("tech_stack", {}))
        has_kubernetes = "Kubernetes" in str(analysis.get("tech_stack", {}))
        
        diagram_lines = [
            "graph TB",
            "    %% Deployment Architecture",
            ""
        ]
        
        # Internet/Users
        diagram_lines.extend([
            "    Users[👥 Users] --> LoadBalancer",
            "    LoadBalancer[⚖️ Load Balancer] --> WebServer",
            ""
        ])
        
        # Application layer
        if has_kubernetes:
            diagram_lines.extend([
                "    WebServer[🌐 Web Server] --> K8s[☸️ Kubernetes Cluster]",
                "    K8s --> AppPods[📦 Application Pods]",
                "    AppPods --> Database[(🗃️ Database)]",
                ""
            ])
        elif has_docker:
            diagram_lines.extend([
                "    WebServer[🌐 Web Server] --> DockerHost[🐳 Docker Host]",
                "    DockerHost --> AppContainers[📦 App Containers]", 
                "    AppContainers --> Database[(🗃️ Database)]",
                ""
            ])
        else:
            diagram_lines.extend([
                "    WebServer[🌐 Web Server] --> AppServer[⚙️ Application Server]",
                "    AppServer --> Database[(🗃️ Database)]",
                ""
            ])
        
        # Add cloud services
        if cloud_services.get("monitoring"):
            diagram_lines.extend([
                "    AppContainers -.-> Monitoring[📊 Monitoring]" if has_docker else "    AppServer -.-> Monitoring[📊 Monitoring]",
                ""
            ])
        
        # Add storage if specified
        if cloud_services.get("storage"):
            diagram_lines.extend([
                "    AppContainers --> Storage[💾 Object Storage]" if has_docker else "    AppServer --> Storage[💾 Object Storage]",
                ""
            ])
        
        # Styling for deployment diagram
        diagram_lines.extend([
            "    %% Styling",
            "    classDef user fill:#e3f2fd,stroke:#1976d2,stroke-width:2px",
            "    classDef infrastructure fill:#f1f8e9,stroke:#388e3c,stroke-width:2px",
            "    classDef application fill:#fce4ec,stroke:#c2185b,stroke-width:2px",
            "    classDef data fill:#fff3e0,stroke:#f57c00,stroke-width:2px",
            "",
            "    class Users,LoadBalancer user",
            "    class WebServer,K8s,DockerHost,AppContainers,AppServer,AppPods infrastructure", 
            "    class Database,Storage data",
            "    class Monitoring application"
        ])
        
        return "\n".join(diagram_lines)
    
    def _generate_tech_stack_diagram(self, analysis: Dict[str, Any]) -> str:
        """Generate a technology stack overview diagram"""
        
        tech_stack = analysis.get("tech_stack", {})
        
        diagram_lines = [
            "graph TD",
            "    %% Technology Stack Overview",
            ""
        ]
        
        # Frontend technologies
        frontend_techs = tech_stack.get("frontend", [])
        if frontend_techs:
            diagram_lines.append("    subgraph Frontend[\"🎨 Frontend Layer\"]")
            for i, tech in enumerate(frontend_techs[:3]):  # Limit to 3 items
                tech_id = f"FE_{i}"
                diagram_lines.append(f"        {tech_id}[{tech}]")
            diagram_lines.append("    end")
            diagram_lines.append("")
        
        # Backend technologies  
        backend_techs = tech_stack.get("backend", [])
        if backend_techs:
            diagram_lines.append("    subgraph Backend[\"⚙️ Backend Layer\"]")
            for i, tech in enumerate(backend_techs[:3]):
                tech_id = f"BE_{i}"
                diagram_lines.append(f"        {tech_id}[{tech}]")
            diagram_lines.append("    end")
            diagram_lines.append("")
        
        # Database technologies
        db_techs = tech_stack.get("database", [])
        if db_techs:
            diagram_lines.append("    subgraph Database[\"🗃️ Data Layer\"]")
            for i, tech in enumerate(db_techs[:3]):
                tech_id = f"DB_{i}"
                diagram_lines.append(f"        {tech_id}[{tech}]")
            diagram_lines.append("    end")
            diagram_lines.append("")
        
        # Infrastructure
        infra_techs = tech_stack.get("infrastructure", [])
        if infra_techs:
            diagram_lines.append("    subgraph Infrastructure[\"☁️ Infrastructure\"]")
            for i, tech in enumerate(infra_techs[:3]):
                tech_id = f"INFRA_{i}"
                diagram_lines.append(f"        {tech_id}[{tech}]")
            diagram_lines.append("    end")
            diagram_lines.append("")
        
        # Add connections between layers
        if frontend_techs and backend_techs:
            diagram_lines.append("    Frontend --> Backend")
        if backend_techs and db_techs:
            diagram_lines.append("    Backend --> Database")
        if backend_techs and infra_techs:
            diagram_lines.append("    Backend -.-> Infrastructure")
        
        diagram_lines.extend([
            "",
            "    %% Styling",
            "    classDef frontend fill:#e8eaf6,stroke:#3f51b5,stroke-width:2px",
            "    classDef backend fill:#f3e5f5,stroke:#9c27b0,stroke-width:2px",
            "    classDef database fill:#e0f2f1,stroke:#009688,stroke-width:2px", 
            "    classDef infrastructure fill:#fff3e0,stroke:#ff9800,stroke-width:2px"
        ])
        
        return "\n".join(diagram_lines)
    
    def generate_mermaid_diagram(self, analysis: Dict[str, Any], diagram_type: str = "architecture") -> str:
        """
        Generate a Mermaid.js diagram based on the analysis
        
        Args:
            analysis: The AI analysis results
            diagram_type: Type of diagram to generate ('architecture', 'deployment', 'tech_stack')
        
        Returns:
            Mermaid.js diagram code as string
        """
        try:
            logger.info(f"Generating {diagram_type} diagram...")
            
            # Generate the actual diagram content first
            if diagram_type == "deployment":
                diagram_code = self._generate_deployment_diagram(analysis)
            elif diagram_type == "tech_stack":
                diagram_code = self._generate_tech_stack_diagram(analysis)
            else:  # default to architecture
                diagram_code = self._generate_architecture_diagram(analysis)
            
            # Log the generated diagram for debugging
            logger.info(f"Generated diagram content (first 200 chars): {diagram_code[:200]}...")
            
            logger.info(f"Successfully generated {diagram_type} diagram")
            return diagram_code
            
        except Exception as e:
            logger.error(f"Failed to generate diagram: {e}")
            logger.error(f"Analysis data: {analysis}")
            # Return a simple fallback diagram
            fallback = self._generate_fallback_diagram(analysis)
            logger.info(f"Generated fallback diagram: {fallback[:200]}...")
            return fallback
    
    def _generate_fallback_diagram(self, analysis: Dict[str, Any]) -> str:
        """Generate a simple fallback diagram when main generation fails"""
        architecture_type = analysis.get("architecture_type", "application")
        
        return f"""graph TD
    A[User Interface] --> B[Application Logic]
    B --> C[Data Storage]
    
    classDef default fill:#f9f9f9,stroke:#333,stroke-width:2px
    
    %% {architecture_type.capitalize()} Architecture
    %% Generated as fallback diagram
"""
    
    def generate_multiple_diagrams(self, analysis: Dict[str, Any]) -> Dict[str, str]:
        """Generate multiple diagram types for comprehensive view"""
        diagrams = {}
        
        try:
            diagrams["architecture"] = self.generate_mermaid_diagram(analysis, "architecture")
            diagrams["deployment"] = self.generate_mermaid_diagram(analysis, "deployment") 
            diagrams["tech_stack"] = self.generate_mermaid_diagram(analysis, "tech_stack")
        except Exception as e:
            logger.error(f"Failed to generate multiple diagrams: {e}")
            diagrams["architecture"] = self._generate_fallback_diagram(analysis)
        
        return diagrams