import React, { useEffect, useRef, useState } from 'react'
import { Download, Eye, EyeOff, Copy, CheckCircle, AlertCircle, Maximize2, RotateCcw } from 'lucide-react'

interface DiagramViewerProps {
  diagram: string
}

export default function DiagramViewer({ diagram }: DiagramViewerProps) {
  const mermaidRef = useRef<HTMLDivElement>(null)
  const [isRendered, setIsRendered] = useState(false)
  const [error, setError] = useState<string | null>(null)
  const [showRaw, setShowRaw] = useState(false)
  const [copied, setCopied] = useState(false)
  const [isFullscreen, setIsFullscreen] = useState(false)
  const [retryCount, setRetryCount] = useState(0)
  const [isRetrying, setIsRetrying] = useState(false)

  const validateDiagram = (diagramContent: string): { isValid: boolean; error?: string } => {
    if (!diagramContent || diagramContent.trim().length === 0) {
      return { isValid: false, error: 'Empty diagram content' }
    }

    // Basic Mermaid syntax validation
    const validTypes = ['graph', 'flowchart', 'sequenceDiagram', 'classDiagram', 'stateDiagram', 'erDiagram', 'journey', 'gantt', 'pie', 'gitgraph']
    const firstLine = diagramContent.trim().split('\n')[0].toLowerCase()
    
    const hasValidType = validTypes.some(type => firstLine.includes(type))
    if (!hasValidType) {
      return { isValid: false, error: 'Invalid diagram type. Must start with a valid Mermaid diagram type.' }
    }

    // Check for common syntax issues
    if (diagramContent.includes('-->') && diagramContent.includes('---')) {
      return { isValid: false, error: 'Mixed arrow types detected. Use consistent arrow syntax.' }
    }

    return { isValid: true }
  }

  useEffect(() => {
    if (!diagram || !mermaidRef.current) return

    const renderDiagram = async () => {
      try {
        setError(null)
        setIsRendered(false)

        // Validate diagram syntax first
        const validation = validateDiagram(diagram)
        if (!validation.isValid) {
          throw new Error(validation.error)
        }

        // Dynamically import mermaid with timeout
        const timeoutPromise = new Promise((_, reject) => {
          setTimeout(() => reject(new Error('Mermaid import timeout')), 10000)
        })
        
        const mermaidPromise = import('mermaid')
        const mermaid = (await Promise.race([mermaidPromise, timeoutPromise]) as any).default
        
        // Initialize mermaid with better error handling
        mermaid.initialize({
          startOnLoad: false,
          theme: 'base',
          themeVariables: {
            primaryColor: '#0ea5e9',
            primaryTextColor: '#1f2937',
            primaryBorderColor: '#0284c7',
            lineColor: '#6b7280',
            sectionBkgColor: '#f9fafb',
            altSectionBkgColor: '#ffffff',
            gridColor: '#e5e7eb',
            secondaryColor: '#f3f4f6',
            tertiaryColor: '#ffffff',
          },
          securityLevel: 'loose',
          fontFamily: 'Inter, system-ui, -apple-system, sans-serif',
          fontSize: 14,
          maxTextSize: 90000,
          maxEdges: 2000,
          maxWidth: 3000,
        })

        // Clear previous content
        if (mermaidRef.current) {
          mermaidRef.current.innerHTML = ''
        }

        // Generate unique ID for this diagram
        const diagramId = `mermaid-${Date.now()}-${Math.random().toString(36).substr(2, 9)}`

        // Add timeout for render operation
        const renderTimeoutPromise = new Promise((_, reject) => {
          setTimeout(() => reject(new Error('Diagram rendering timeout (30s)')), 30000)
        })

        const renderPromise = mermaid.render(diagramId, diagram)
        const { svg } = await Promise.race([renderPromise, renderTimeoutPromise]) as any
        
        if (mermaidRef.current && svg) {
          // Sanitize SVG content
          const sanitizedSvg = svg.replace(/<script[^>]*>.*?<\/script>/gi, '')
          mermaidRef.current.innerHTML = sanitizedSvg
          setIsRendered(true)
          setError(null)
        } else {
          throw new Error('No SVG content generated')
        }
      } catch (err) {
        console.error('Mermaid rendering error:', err)
        const errorMessage = err instanceof Error ? err.message : 'Unknown rendering error'
        setError(`Failed to render diagram: ${errorMessage}`)
        setIsRendered(false)
        
        // Fallback: show raw diagram code if rendering fails
        if (mermaidRef.current) {
          mermaidRef.current.innerHTML = `
            <div class="bg-gray-50 border-2 border-dashed border-gray-300 rounded-xl p-8 text-center">
              <div class="text-gray-600 mb-4">
                <svg class="mx-auto h-12 w-12" fill="none" viewBox="0 0 24 24" stroke="currentColor">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z" />
                </svg>
              </div>
              <h3 class="text-lg font-medium text-gray-900 mb-2">Diagram Preview Unavailable</h3>
              <p class="text-gray-600 mb-4">The diagram could not be rendered, but you can view the source code below.</p>
              <button onclick="document.querySelector('[data-show-raw]').click()" class="inline-flex items-center px-4 py-2 border border-gray-300 shadow-sm text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50">
                View Source Code
              </button>
            </div>
          `
        }
      }
    }

    renderDiagram()
  }, [diagram])

  const downloadDiagram = () => {
    if (!mermaidRef.current) return

    const svgElement = mermaidRef.current.querySelector('svg')
    if (!svgElement) return

    // Convert SVG to blob and download
    const svgData = new XMLSerializer().serializeToString(svgElement)
    const svgBlob = new Blob([svgData], { type: 'image/svg+xml;charset=utf-8' })
    const url = URL.createObjectURL(svgBlob)

    const link = document.createElement('a')
    link.href = url
    link.download = 'system-design-diagram.svg'
    document.body.appendChild(link)
    link.click()
    document.body.removeChild(link)
    URL.revokeObjectURL(url)
  }

  const copyDiagramCode = async () => {
    try {
      await navigator.clipboard.writeText(diagram)
      setCopied(true)
      setTimeout(() => setCopied(false), 2000)
    } catch (err) {
      console.error('Failed to copy:', err)
    }
  }

  const toggleFullscreen = () => {
    setIsFullscreen(!isFullscreen)
  }

  const retryRender = async () => {
    if (isRetrying) return
    
    setIsRetrying(true)
    setError(null)
    setIsRendered(false)
    
    // Exponential backoff for retries
    const delay = Math.min(1000 * Math.pow(2, retryCount), 5000)
    await new Promise(resolve => setTimeout(resolve, delay))
    
    setRetryCount(prev => prev + 1)
    
    // Force re-render by updating a dummy state
    const event = new CustomEvent('forceRender', { detail: { timestamp: Date.now() } })
    window.dispatchEvent(event)
    
    setTimeout(() => setIsRetrying(false), 1000)
  }

  // Reset retry count when diagram changes
  useEffect(() => {
    setRetryCount(0)
  }, [diagram])

  if (!diagram) return null

  return (
    <>
      <div className="card-elevated overflow-hidden">
        <div className="border-b border-gray-100 px-8 py-6">
          <div className="flex items-center justify-between">
            <h2 className="text-2xl font-bold text-gray-900 flex items-center">
              <Eye className="h-7 w-7 mr-3 text-blue-600" />
              System Design Diagram
            </h2>
            
            <div className="flex items-center gap-2">
              <button
                onClick={() => setShowRaw(!showRaw)}
                className="btn-ghost"
              >
                {showRaw ? <EyeOff className="h-4 w-4 mr-2" /> : <Eye className="h-4 w-4 mr-2" />}
                {showRaw ? 'Hide Code' : 'View Code'}
              </button>
              
              {error && (
                <button
                  onClick={retryRender}
                  className="btn-ghost text-yellow-600 hover:text-yellow-700"
                >
                  <RotateCcw className="h-4 w-4 mr-2" />
                  Retry
                </button>
              )}
              
              {isRendered && (
                <>
                  <button
                    onClick={toggleFullscreen}
                    className="btn-ghost"
                  >
                    <Maximize2 className="h-4 w-4 mr-2" />
                    Fullscreen
                  </button>
                  
                  <button
                    onClick={downloadDiagram}
                    className="btn-primary"
                  >
                    <Download className="h-4 w-4 mr-2" />
                    Download SVG
                  </button>
                </>
              )}
            </div>
          </div>
        </div>

        <div className="p-8">
          {error && (
            <div className="mb-8 card border-l-4 border-l-red-500 p-6">
              <div className="flex items-start">
                <AlertCircle className="h-6 w-6 text-red-500 mt-0.5 mr-4" />
                <div className="flex-1">
                  <h3 className="text-lg font-semibold text-red-800 mb-2">
                    Diagram Rendering Failed
                  </h3>
                  <p className="text-red-700 mb-4">{error}</p>
                  
                  {/* Troubleshooting hints */}
                  <div className="bg-red-50 rounded-lg p-4 mb-4">
                    <h4 className="font-medium text-red-800 mb-2">Common Solutions:</h4>
                    <ul className="text-sm text-red-700 space-y-1">
                      <li>• Check if the diagram syntax is valid Mermaid code</li>
                      <li>• Ensure all node names are properly quoted if they contain spaces</li>
                      <li>• Verify that arrow connections use consistent syntax</li>
                      <li>• Try refreshing the page if this persists</li>
                    </ul>
                  </div>

                  <div className="flex flex-wrap items-center gap-3">
                    <button
                      onClick={retryRender}
                      disabled={isRetrying}
                      className={`btn-secondary text-red-600 border-red-200 hover:bg-red-50 ${
                        isRetrying ? 'opacity-50 cursor-not-allowed' : ''
                      }`}
                    >
                      <RotateCcw className={`h-4 w-4 mr-2 ${isRetrying ? 'animate-spin' : ''}`} />
                      {isRetrying ? `Retrying... (${retryCount}/3)` : 'Try Again'}
                    </button>
                    <button
                      onClick={() => setShowRaw(true)}
                      className="btn-ghost text-red-600 hover:text-red-700"
                    >
                      View Source Code
                    </button>
                    {retryCount >= 3 && (
                      <button
                        onClick={() => window.location.reload()}
                        className="btn-ghost text-gray-600 hover:text-gray-700"
                      >
                        Refresh Page
                      </button>
                    )}
                  </div>
                </div>
              </div>
            </div>
          )}

          {showRaw && (
            <div className="mb-8 card p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">Mermaid Source Code</h3>
                <button
                  onClick={copyDiagramCode}
                  className={`btn-ghost transition-all duration-200 ${
                    copied ? 'text-green-600 hover:text-green-700' : 'text-gray-600 hover:text-gray-700'
                  }`}
                >
                  {copied ? (
                    <>
                      <CheckCircle className="h-4 w-4 mr-2" />
                      Copied!
                    </>
                  ) : (
                    <>
                      <Copy className="h-4 w-4 mr-2" />
                      Copy Code
                    </>
                  )}
                </button>
              </div>
              <div className="bg-gray-950 rounded-xl p-6 overflow-x-auto">
                <pre className="text-sm text-gray-300 font-mono">
                  <code>{diagram}</code>
                </pre>
              </div>
            </div>
          )}

          {!error && (
            <div className="mermaid-container min-h-[500px] relative">
              {!isRendered && (
                <div className="absolute inset-0 flex flex-col items-center justify-center bg-gradient-to-br from-blue-50 to-purple-50 rounded-xl border-2 border-dashed border-blue-200">
                  <div className="relative mb-6">
                    <div className="loading-spinner h-12 w-12"></div>
                    <div className="absolute inset-0 rounded-full bg-blue-500 animate-ping opacity-25"></div>
                  </div>
                  <div className="text-center max-w-md">
                    <p className="text-lg font-medium text-gray-700 mb-2">
                      {isRetrying ? `Retrying diagram rendering... (${retryCount}/3)` : 'Rendering diagram...'}
                    </p>
                    <p className="text-sm text-gray-500 mb-4">
                      Creating beautiful visualizations from your repository analysis
                    </p>
                    
                    {/* Progress steps */}
                    <div className="flex justify-center space-x-4 text-xs text-gray-400">
                      <div className="flex items-center">
                        <div className="w-2 h-2 rounded-full bg-green-400 mr-1"></div>
                        Parsing
                      </div>
                      <div className="flex items-center">
                        <div className="w-2 h-2 rounded-full bg-blue-400 animate-pulse mr-1"></div>
                        Rendering
                      </div>
                      <div className="flex items-center">
                        <div className="w-2 h-2 rounded-full bg-gray-300 mr-1"></div>
                        Finalizing
                      </div>
                    </div>
                  </div>
                </div>
              )}
              <div 
                ref={mermaidRef}
                className={`mermaid transition-all duration-700 ${
                  isRendered ? 'opacity-100 scale-100' : 'opacity-0 scale-95'
                } ${isRendered ? 'min-h-0' : 'min-h-[500px]'}`}
              />
            </div>
          )}

          {isRendered && (
            <div className="mt-8 pt-6 border-t border-gray-100">
              <div className="flex flex-col sm:flex-row items-center justify-between">
                <div className="flex items-center space-x-4 mb-4 sm:mb-0">
                  <div className="flex items-center text-sm text-green-600">
                    <CheckCircle className="h-4 w-4 mr-2" />
                    Diagram rendered successfully
                  </div>
                </div>
                
                <div className="text-center sm:text-right">
                  <p className="text-sm text-gray-500 mb-1">
                    Powered by{' '}
                    <a 
                      href="https://mermaid.js.org/" 
                      target="_blank" 
                      rel="noopener noreferrer"
                      className="text-blue-600 hover:text-blue-700 font-medium"
                    >
                      Mermaid.js
                    </a>
                  </p>
                  <p className="text-xs text-gray-400">
                    Interactive • Scalable • Export-ready
                  </p>
                </div>
              </div>
            </div>
          )}
        </div>
      </div>

      {/* Fullscreen Modal */}
      {isFullscreen && (
        <div className="fixed inset-0 bg-black bg-opacity-75 z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-2xl w-full h-full max-w-7xl max-h-full overflow-auto">
            <div className="flex items-center justify-between p-6 border-b border-gray-200">
              <h3 className="text-xl font-semibold text-gray-900">System Design Diagram - Fullscreen</h3>
              <button
                onClick={toggleFullscreen}
                className="btn-ghost"
              >
                ✕ Close
              </button>
            </div>
            <div className="p-8">
              <div 
                dangerouslySetInnerHTML={{ 
                  __html: mermaidRef.current?.innerHTML || '' 
                }}
                className="mermaid flex justify-center"
              />
            </div>
          </div>
        </div>
      )}
    </>
  )
}