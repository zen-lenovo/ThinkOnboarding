import React, { useState } from 'react'
import { Send, Github, Sparkles, ArrowRight } from 'lucide-react'

interface GitHubUrlInputProps {
  onAnalyze: (url: string) => void
  isAnalyzing: boolean
}

export default function GitHubUrlInput({ onAnalyze, isAnalyzing }: GitHubUrlInputProps) {
  const [url, setUrl] = useState('')
  const [isValidUrl, setIsValidUrl] = useState(true)
  const [isFocused, setIsFocused] = useState(false)

  const validateGitHubUrl = (url: string): boolean => {
    const githubUrlPattern = /^https:\/\/github\.com\/[\w\-\.]+\/[\w\-\.]+\/?.*$/
    return githubUrlPattern.test(url)
  }

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    
    if (!url.trim()) {
      setIsValidUrl(false)
      return
    }

    if (!validateGitHubUrl(url)) {
      setIsValidUrl(false)
      return
    }

    setIsValidUrl(true)
    onAnalyze(url)
  }

  const handleUrlChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const newUrl = e.target.value
    setUrl(newUrl)
    
    if (newUrl && !validateGitHubUrl(newUrl)) {
      setIsValidUrl(false)
    } else {
      setIsValidUrl(true)
    }
  }

  const exampleRepos = [
    { url: 'https://github.com/microsoft/vscode', name: 'VS Code', type: 'Desktop App' },
    { url: 'https://github.com/facebook/react', name: 'React', type: 'Library' },
    { url: 'https://github.com/django/django', name: 'Django', type: 'Web Framework' },
  ]

  return (
    <div className="card-elevated p-8 md:p-10">
      <div className="text-center mb-8">
        <div className={`inline-flex items-center justify-center w-16 h-16 rounded-2xl mb-6 transition-all duration-300 ${
          isFocused ? 'bg-primary-100 scale-110' : 'bg-gray-100'
        }`}>
          <Github className={`h-8 w-8 transition-colors duration-300 ${
            isFocused ? 'text-primary-600' : 'text-gray-600'
          }`} />
        </div>
        
        <h2 className="text-2xl md:text-3xl font-bold text-gray-900 mb-4">
          Analyze Any GitHub Repository
        </h2>
        <p className="text-lg text-gray-600 max-w-md mx-auto text-balance">
          Transform code into insights. Paste any public GitHub URL below to get started.
        </p>
      </div>

      <form onSubmit={handleSubmit} className="space-y-6">
        <div className="relative">
          <label htmlFor="github-url" className="block text-sm font-medium text-gray-700 mb-2">
            Repository URL
          </label>
          <div className="relative group">
            <input
              id="github-url"
              type="url"
              value={url}
              onChange={handleUrlChange}
              onFocus={() => setIsFocused(true)}
              onBlur={() => setIsFocused(false)}
              placeholder="https://github.com/owner/repository"
              className={`input-field text-lg h-14 pr-12 transition-all duration-200 ${
                !isValidUrl ? 'input-error' : 'group-hover:border-primary-300'
              } ${isFocused ? 'ring-2 ring-primary-500 border-primary-500' : ''}`}
              disabled={isAnalyzing}
            />
            <Github className={`absolute right-4 top-1/2 transform -translate-y-1/2 h-5 w-5 transition-colors duration-200 ${
              isFocused ? 'text-primary-500' : 'text-gray-400'
            }`} />
          </div>
          
          {!isValidUrl && (
            <div className="mt-3 flex items-start">
              <div className="text-error-500 text-sm mr-2">⚠️</div>
              <p className="text-sm text-error-600">
                Please enter a valid GitHub repository URL (e.g., https://github.com/owner/repo)
              </p>
            </div>
          )}
        </div>

        <button
          type="submit"
          disabled={isAnalyzing || !url.trim() || !isValidUrl}
          className={`btn-primary w-full h-14 text-lg font-semibold ${
            isAnalyzing ? 'cursor-not-allowed opacity-70' : 'hover:scale-[1.02] active:scale-[0.98]'
          } transition-all duration-200`}
        >
          {isAnalyzing ? (
            <div className="flex items-center justify-center">
              <div className="loading-spinner mr-3 h-5 w-5 border-white border-t-transparent"></div>
              Analyzing Repository...
            </div>
          ) : (
            <div className="flex items-center justify-center">
              <Sparkles className="h-5 w-5 mr-3" />
              Analyze with AI
              <ArrowRight className="h-5 w-5 ml-3" />
            </div>
          )}
        </button>
      </form>

      {!isAnalyzing && (
        <div className="mt-8 border-t pt-8">
          <h3 className="text-sm font-medium text-gray-700 mb-4 text-center">
            Popular examples to try
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-3">
            {exampleRepos.map((repo, index) => (
              <button
                key={index}
                onClick={() => setUrl(repo.url)}
                disabled={isAnalyzing}
                className="p-4 text-left border border-gray-200 rounded-xl hover:border-primary-300 hover:bg-primary-50 transition-all duration-200 group disabled:opacity-50 disabled:cursor-not-allowed"
              >
                <div className="flex items-center justify-between mb-2">
                  <h4 className="font-medium text-gray-900 group-hover:text-primary-700">
                    {repo.name}
                  </h4>
                  <ArrowRight className="h-4 w-4 text-gray-400 group-hover:text-primary-500 transition-colors" />
                </div>
                <p className="text-xs text-gray-500 mb-2">{repo.type}</p>
                <p className="text-xs text-gray-400 truncate font-mono">
                  {repo.url.replace('https://github.com/', '')}
                </p>
              </button>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}