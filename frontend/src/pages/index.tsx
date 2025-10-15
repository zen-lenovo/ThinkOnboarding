import React, { useState, useEffect } from 'react'
import Head from 'next/head'
import { GitBranch, Loader2, Download, Eye, Sparkles, Shield, Zap, ArrowRight } from 'lucide-react'
import GitHubUrlInput from '../components/GitHubUrlInput'
import AnalysisResults from '../components/AnalysisResults'
import DiagramViewer from '../components/DiagramViewer'

interface AnalysisData {
  success: boolean
  message: string
  analysis: any
  diagram: string
}

export default function Home() {
  const [isAnalyzing, setIsAnalyzing] = useState(false)
  const [analysisData, setAnalysisData] = useState<AnalysisData | null>(null)
  const [error, setError] = useState<string | null>(null)

  const handleAnalyze = async (githubUrl: string) => {
    setIsAnalyzing(true)
    setError(null)
    setAnalysisData(null)

    try {
      const response = await fetch('http://localhost:8000/analyze', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ url: githubUrl }),
      })

      const data = await response.json()

      if (data.success) {
        setAnalysisData(data)
      } else {
        setError(data.message || 'Analysis failed')
      }
    } catch (err) {
      setError('Failed to connect to analysis service. Make sure the backend is running.')
    } finally {
      setIsAnalyzing(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-surface">
      <Head>
        <title>System Design Generator - Visualize Any Repository</title>
        <meta name="description" content="Generate professional system design diagrams from GitHub repositories using local AI. Privacy-focused, beautiful, and instant." />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        <link rel="icon" href="/favicon.ico" />
      </Head>

      {/* Hero Section */}
      <section className="relative overflow-hidden bg-white">
        <div className="absolute inset-0 bg-gradient-to-br from-primary-50 via-white to-primary-50"></div>
        <div className="relative">
          <div className="mx-auto max-w-7xl px-6 pb-24 pt-16 sm:pb-32 lg:px-8 lg:pt-24">
            <div className="mx-auto max-w-4xl text-center">
              <div className="mb-8 inline-flex items-center rounded-full bg-primary-100 px-4 py-2 text-sm font-medium text-primary-800 animate-fade-in">
                <Sparkles className="mr-2 h-4 w-4" />
                Powered by Local AI
              </div>
              
              <h1 className="text-5xl font-bold tracking-tight text-gray-900 sm:text-6xl lg:text-7xl animate-slide-up">
                <span className="text-balance">Visualize any</span>{' '}
                <span className="bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                  codebase
                </span>
                <br className="hidden sm:block" />
                <span className="text-balance">instantly</span>
              </h1>
              
              <p className="mt-8 text-xl leading-8 text-gray-600 max-w-2xl mx-auto text-balance animate-slide-up">
                Transform GitHub repositories into beautiful system design diagrams using local AI. 
                Privacy-focused, professional, and blazing fast.
              </p>

              <div className="mt-12 flex flex-col sm:flex-row gap-4 justify-center items-center animate-scale-in">
                <div className="inline-flex items-center text-sm text-gray-500">
                  <Shield className="mr-2 h-4 w-4 text-green-500" />
                  100% Local Processing
                </div>
                <div className="inline-flex items-center text-sm text-gray-500">
                  <Zap className="mr-2 h-4 w-4 text-yellow-500" />
                  Instant Analysis
                </div>
                <div className="inline-flex items-center text-sm text-gray-500">
                  <Eye className="mr-2 h-4 w-4 text-blue-500" />
                  Interactive Diagrams
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Input Section */}
      <main className="relative -mt-8">
        <div className="mx-auto max-w-5xl px-6 lg:px-8">
          <div className="animate-slide-up">
            <GitHubUrlInput
              onAnalyze={handleAnalyze}
              isAnalyzing={isAnalyzing}
            />
          </div>
        </div>

        {/* Loading State */}
        {isAnalyzing && (
          <div className="mx-auto max-w-5xl px-6 lg:px-8 mt-8">
            <div className="card-elevated p-12 text-center animate-fade-in">
              <div className="relative">
                <div className="loading-spinner mx-auto mb-6 h-12 w-12"></div>
                <div className="absolute inset-0 rounded-full bg-primary-100 animate-ping opacity-25"></div>
              </div>
              <h3 className="text-xl font-semibold text-gray-900 mb-3">
                Analyzing Repository
              </h3>
              <p className="text-gray-600 max-w-md mx-auto">
                Our AI is examining the repository structure, dependencies, and architecture patterns. 
                This typically takes 15-30 seconds.
              </p>
              <div className="mt-6 flex justify-center">
                <div className="flex space-x-2">
                  <div className="w-2 h-2 bg-primary-500 rounded-full animate-bounce"></div>
                  <div className="w-2 h-2 bg-primary-500 rounded-full animate-bounce" style={{animationDelay: '0.1s'}}></div>
                  <div className="w-2 h-2 bg-primary-500 rounded-full animate-bounce" style={{animationDelay: '0.2s'}}></div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Error State */}
        {error && (
          <div className="mx-auto max-w-5xl px-6 lg:px-8 mt-8">
            <div className="card border-l-4 border-l-red-500 p-6 animate-slide-up">
              <div className="flex items-start">
                <div className="flex-shrink-0">
                  <div className="h-6 w-6 text-red-500 text-xl">⚠️</div>
                </div>
                <div className="ml-4">
                  <h3 className="text-lg font-semibold text-red-800">
                    Analysis Failed
                  </h3>
                  <p className="mt-2 text-red-700">{error}</p>
                  <div className="mt-4">
                    <button
                      onClick={() => setError(null)}
                      className="btn-ghost text-red-600 hover:text-red-700"
                    >
                      Dismiss
                    </button>
                  </div>
                </div>
              </div>
            </div>
          </div>
        )}

        {/* Results */}
        {analysisData && !isAnalyzing && (
          <div className="mx-auto max-w-7xl px-6 lg:px-8 mt-12 space-y-12 animate-fade-in">
            <AnalysisResults analysis={analysisData.analysis} />
            <DiagramViewer diagram={analysisData.diagram} />
          </div>
        )}

        {/* Features Section */}
        {!analysisData && !isAnalyzing && (
          <div className="mx-auto max-w-6xl px-6 lg:px-8 mt-24 mb-24">
            <div className="text-center mb-16">
              <h2 className="text-3xl font-bold text-gray-900 mb-4">
                Why developers love our tool
              </h2>
              <p className="text-xl text-gray-600 max-w-2xl mx-auto">
                Get instant insights into any codebase with professional-grade analysis and beautiful visualizations.
              </p>
            </div>
            
            <div className="grid lg:grid-cols-3 gap-8">
              <div className="card p-8 text-center hover:scale-105 transition-transform duration-300">
                <div className="w-16 h-16 bg-primary-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
                  <GitBranch className="h-8 w-8 text-primary-600" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-4">
                  Smart Repository Analysis
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  Automatically detects frameworks, dependencies, and architectural patterns. 
                  Understands everything from monoliths to microservices.
                </p>
              </div>
              
              <div className="card p-8 text-center hover:scale-105 transition-transform duration-300">
                <div className="w-16 h-16 bg-green-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
                  <Shield className="h-8 w-8 text-green-600" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-4">
                  Privacy-First AI
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  Powered by Ollama running locally on your machine. 
                  Your code never leaves your environment - complete privacy guaranteed.
                </p>
              </div>
              
              <div className="card p-8 text-center hover:scale-105 transition-transform duration-300">
                <div className="w-16 h-16 bg-yellow-100 rounded-2xl flex items-center justify-center mx-auto mb-6">
                  <Sparkles className="h-8 w-8 text-yellow-600" />
                </div>
                <h3 className="text-xl font-semibold text-gray-900 mb-4">
                  Beautiful Diagrams
                </h3>
                <p className="text-gray-600 leading-relaxed">
                  Interactive Mermaid.js diagrams that you can customize, export, 
                  and share. Perfect for documentation and presentations.
                </p>
              </div>
            </div>

            {/* CTA Section */}
            <div className="mt-16 text-center">
              <div className="card-elevated p-8 bg-gradient-primary text-white">
                <h3 className="text-2xl font-bold mb-4">
                  Ready to visualize your codebase?
                </h3>
                <p className="text-primary-100 mb-6 max-w-md mx-auto">
                  Join thousands of developers who trust our tool for architectural insights.
                </p>
                <div className="inline-flex items-center text-sm text-primary-100">
                  <ArrowRight className="mr-2 h-4 w-4" />
                  Just paste a GitHub URL above to get started
                </div>
              </div>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="border-t bg-white">
        <div className="mx-auto max-w-7xl px-6 py-12 lg:px-8">
          <div className="flex flex-col md:flex-row items-center justify-between">
            <div className="flex items-center mb-4 md:mb-0">
              <GitBranch className="h-6 w-6 text-primary-600 mr-3" />
              <span className="font-semibold text-gray-900">System Design Generator</span>
            </div>
            <p className="text-sm text-gray-500">
              Built with ❤️ using Next.js, FastAPI, and Ollama
            </p>
          </div>
        </div>
      </footer>
    </div>
  )
}