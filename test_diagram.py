#!/usr/bin/env python3
"""
Direct test of the diagram generator to debug the Mermaid validation issue
"""

import sys
import os

# Add the services directory to the path
sys.path.append(os.path.join(os.path.dirname(__file__), 'backend', 'services'))

from diagram_generator import DiagramGenerator

def test_diagram_generation():
    """Test the diagram generator directly"""
    
    # Sample analysis data similar to what the AI would generate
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
    
    # Create diagram generator
    generator = DiagramGenerator()
    
    try:
        print("🧪 Testing diagram generation...")
        
        # Generate architecture diagram
        diagram = generator.generate_mermaid_diagram(sample_analysis, "architecture")
        
        print("✅ Diagram generated successfully!")
        print("📋 Generated diagram:")
        print("=" * 60)
        print(diagram)
        print("=" * 60)
        
        # Check if it starts with a valid Mermaid type
        first_line = diagram.strip().split('\n')[0]
        print(f"\n🔍 First line: '{first_line}'")
        
        valid_types = ['graph', 'flowchart', 'sequenceDiagram', 'classDiagram', 'stateDiagram']
        is_valid = any(first_line.lower().startswith(t.lower()) for t in valid_types)
        
        print(f"✅ Valid Mermaid diagram: {is_valid}")
        
        if not is_valid:
            print("❌ Issue: Diagram does not start with valid Mermaid type!")
            
        return diagram, is_valid
        
    except Exception as e:
        print(f"❌ Error generating diagram: {e}")
        import traceback
        traceback.print_exc()
        return None, False

if __name__ == "__main__":
    print("🚀 Testing System Design Generator - Diagram Generation")
    print("=" * 60)
    
    diagram, is_valid = test_diagram_generation()
    
    if diagram and is_valid:
        print("\n🎉 SUCCESS: Diagram generation is working correctly!")
    else:
        print("\n💥 FAILURE: Diagram generation has issues!")
    
    print("\nTest completed.")