import React from 'react'
import { Code, Database, Server, Cloud, Shield, BarChart3, Layers, Cpu, Users, Building, Globe, Smartphone } from 'lucide-react'

interface AnalysisResultsProps {
  analysis: any
}

export default function AnalysisResults({ analysis }: AnalysisResultsProps) {
  if (!analysis) return null

  const techStack = analysis.tech_stack || {}
  const components = analysis.system_components || []
  const architectureType = analysis.architecture_type || 'unknown'
  const complexityLevel = analysis.complexity_level || 'medium'

  const getComplexityBadge = (level: string) => {
    switch (level) {
      case 'low': return 'badge bg-green-100 text-green-800'
      case 'high': return 'badge bg-red-100 text-red-800'
      default: return 'badge bg-yellow-100 text-yellow-800'
    }
  }

  const getArchitectureIcon = (type: string) => {
    const iconClass = "h-5 w-5"
    switch (type) {
      case 'microservices': return <Cloud className={iconClass} />
      case 'monolith': return <Server className={iconClass} />
      case 'serverless': return <BarChart3 className={iconClass} />
      case 'desktop': return <Cpu className={iconClass} />
      case 'mobile': return <Smartphone className={iconClass} />
      case 'library': return <Layers className={iconClass} />
      case 'enterprise': return <Building className={iconClass} />
      case 'web': return <Globe className={iconClass} />
      default: return <Code className={iconClass} />
    }
  }

  const getCategoryIcon = (category: string) => {
    const iconClass = "h-4 w-4"
    switch (category) {
      case 'frontend': return <Code className={iconClass} />
      case 'backend': return <Server className={iconClass} />
      case 'database': return <Database className={iconClass} />
      case 'infrastructure': return <Cloud className={iconClass} />
      case 'tools': return <Layers className={iconClass} />
      default: return <Code className={iconClass} />
    }
  }

  const getComponentTypeConfig = (type: string) => {
    switch (type) {
      case 'frontend': return { 
        bg: 'bg-blue-100', 
        text: 'text-blue-700',
        icon: <Code className="h-4 w-4" />
      }
      case 'backend': return { 
        bg: 'bg-purple-100', 
        text: 'text-purple-700',
        icon: <Server className="h-4 w-4" />
      }
      case 'database': return { 
        bg: 'bg-green-100', 
        text: 'text-green-700',
        icon: <Database className="h-4 w-4" />
      }
      case 'service': return { 
        bg: 'bg-yellow-100', 
        text: 'text-yellow-700',
        icon: <Cloud className="h-4 w-4" />
      }
      default: return { 
        bg: 'bg-gray-100', 
        text: 'text-gray-700',
        icon: <Layers className="h-4 w-4" />
      }
    }
  }

  return (
    <div className="space-y-8">
      {/* Header with Key Metrics */}
      <div className="card-elevated p-8">
        <div className="flex items-center justify-between mb-6">
          <h2 className="text-2xl font-bold text-gray-900 flex items-center">
            <BarChart3 className="h-7 w-7 mr-3 text-primary-600" />
            Analysis Results
          </h2>
          <div className="flex items-center space-x-2 text-sm text-gray-500">
            <Users className="h-4 w-4" />
            <span>AI-powered insights</span>
          </div>
        </div>

        {/* Key Metrics Cards */}
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
          <div className="card p-6 text-center hover:shadow-medium transition-all duration-300">
            <div className="w-12 h-12 bg-primary-100 rounded-xl flex items-center justify-center mx-auto mb-4">
              {getArchitectureIcon(architectureType)}
            </div>
            <h3 className="font-semibold text-gray-900 mb-2">Architecture Type</h3>
            <p className="text-lg font-medium text-primary-600 capitalize">{architectureType}</p>
          </div>

          <div className="card p-6 text-center hover:shadow-medium transition-all duration-300">
            <div className="w-12 h-12 bg-yellow-100 rounded-xl flex items-center justify-center mx-auto mb-4">
              <Shield className="h-6 w-6 text-yellow-600" />
            </div>
            <h3 className="font-semibold text-gray-900 mb-2">Complexity Level</h3>
            <span className={getComplexityBadge(complexityLevel)}>
              {complexityLevel}
            </span>
          </div>

          <div className="card p-6 text-center hover:shadow-medium transition-all duration-300">
            <div className="w-12 h-12 bg-green-100 rounded-xl flex items-center justify-center mx-auto mb-4">
              <Layers className="h-6 w-6 text-green-600" />
            </div>
            <h3 className="font-semibold text-gray-900 mb-2">Components</h3>
            <p className="text-lg font-medium text-green-600">{components.length} identified</p>
          </div>
        </div>
      </div>

      {/* Technology Stack */}
      <div className="card-elevated p-8">
        <h3 className="text-xl font-semibold text-gray-900 mb-6 flex items-center">
          <Server className="h-6 w-6 mr-3 text-primary-600" />
          Technology Stack
        </h3>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {Object.entries(techStack).map(([category, technologies]) => (
            <div key={category} className="card p-6 hover:shadow-medium transition-all duration-300">
              <div className="flex items-center mb-4">
                <div className="w-8 h-8 bg-gray-100 rounded-lg flex items-center justify-center mr-3">
                  {getCategoryIcon(category)}
                </div>
                <h4 className="font-semibold text-gray-900 capitalize">{category}</h4>
              </div>
              
              <div className="space-y-2">
                {(technologies as string[]).slice(0, 4).map((tech, index) => (
                  <div
                    key={index}
                    className="badge badge-gray text-left justify-start w-full"
                  >
                    {tech}
                  </div>
                ))}
                {(technologies as string[]).length > 4 && (
                  <div className="text-xs text-gray-500 mt-2">
                    +{(technologies as string[]).length - 4} more technologies
                  </div>
                )}
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* System Components */}
      <div className="card-elevated p-8">
        <h3 className="text-xl font-semibold text-gray-900 mb-6 flex items-center">
          <Layers className="h-6 w-6 mr-3 text-primary-600" />
          System Components
        </h3>
        
        <div className="space-y-4">
          {components.map((component: any, index: number) => {
            const config = getComponentTypeConfig(component.type)
            return (
              <div key={index} className="card p-6 hover:shadow-medium transition-all duration-300">
                <div className="flex items-start">
                  <div className={`flex-shrink-0 w-12 h-12 rounded-xl flex items-center justify-center mr-4 ${config.bg} ${config.text}`}>
                    {config.icon}
                  </div>
                  <div className="flex-1 min-w-0">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="text-lg font-semibold text-gray-900">{component.name}</h4>
                      <span className="badge badge-primary">
                        {component.technology}
                      </span>
                    </div>
                    <p className="text-gray-600 leading-relaxed">{component.description}</p>
                  </div>
                </div>
              </div>
            )
          })}
        </div>
      </div>

      {/* Additional Insights */}
      {(analysis.scalability_considerations || analysis.security_features || analysis.deployment_strategy) && (
        <div className="card-elevated p-8">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Additional Insights</h3>
          
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            {analysis.deployment_strategy && (
              <div className="space-y-3">
                <h4 className="font-semibold text-gray-900 flex items-center">
                  <Cloud className="h-5 w-5 mr-2 text-blue-600" />
                  Deployment Strategy
                </h4>
                <div className="card p-4 bg-gray-50 border-l-4 border-l-blue-500">
                  <p className="text-gray-700">{analysis.deployment_strategy}</p>
                </div>
              </div>
            )}
            
            {analysis.scalability_considerations && (
              <div className="space-y-3">
                <h4 className="font-semibold text-gray-900 flex items-center">
                  <BarChart3 className="h-5 w-5 mr-2 text-green-600" />
                  Scalability
                </h4>
                <div className="card p-4 bg-gray-50 border-l-4 border-l-green-500">
                  <p className="text-gray-700">{analysis.scalability_considerations}</p>
                </div>
              </div>
            )}
            
            {analysis.security_features && (
              <div className="space-y-3">
                <h4 className="font-semibold text-gray-900 flex items-center">
                  <Shield className="h-5 w-5 mr-2 text-yellow-600" />
                  Security
                </h4>
                <div className="card p-4 bg-gray-50 border-l-4 border-l-yellow-500">
                  <p className="text-gray-700">{analysis.security_features}</p>
                </div>
              </div>
            )}

            {analysis.architecture_patterns && analysis.architecture_patterns.length > 0 && (
              <div className="space-y-3">
                <h4 className="font-semibold text-gray-900 flex items-center">
                  <Layers className="h-5 w-5 mr-2 text-purple-600" />
                  Architecture Patterns
                </h4>
                <div className="flex flex-wrap gap-2">
                  {analysis.architecture_patterns.map((pattern: string, index: number) => (
                    <span key={index} className="badge badge-primary">
                      {pattern}
                    </span>
                  ))}
                </div>
              </div>
            )}
          </div>
        </div>
      )}
    </div>
  )
}