import { useState } from 'react'
import './App.css'

function App() {
  const [question, setQuestion] = useState('')
  const [sql, setSql] = useState('')
  const [result, setResult] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSubmit = async (e) => {
    e.preventDefault()
    setLoading(true)
    setError('')
    setSql('')
    setResult(null)

    try {
      const response = await fetch('http://localhost:5000/api/query', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ question }),
      })

      const data = await response.json()

      if (data.success) {
        setSql(data.sql)
        setResult(data.result)
      } else {
        setError(data.error || 'An error occurred')
      }
    } catch (err) {
      setError('Failed to connect to server: ' + err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="container">
      <h1>🤖 AI Database Assistant</h1>
      <p className="subtitle">Transform natural language into SQL queries instantly</p>

      <form onSubmit={handleSubmit}>
        <div className="input-group">
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            placeholder="e.g., Show all smokers with high charges"
            className="question-input"
            disabled={loading}
          />
          <button type="submit" disabled={loading || !question}>
            {loading ? 'Processing...' : 'Run Query'}
          </button>
        </div>
      </form>

      {error && (
        <div className="error-box">
          <strong>Error:</strong> {error}
        </div>
      )}

      {sql && (
        <div className="result-section">
          <h2>Generated SQL</h2>
          <pre className="sql-code">{sql}</pre>
        </div>
      )}

      {result && (
        <div className="result-section">
          <h2>Results</h2>
          {Array.isArray(result) ? (
            <div className="table-container">
              <table>
                <thead>
                  <tr>
                    {Object.keys(result[0] || {}).map((key) => (
                      <th key={key}>{key}</th>
                    ))}
                  </tr>
                </thead>
                <tbody>
                  {result.map((row, idx) => (
                    <tr key={idx}>
                      {Object.values(row).map((val, i) => (
                        <td key={i}>{String(val)}</td>
                      ))}
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          ) : (
            <pre>{JSON.stringify(result, null, 2)}</pre>
          )}
        </div>
      )}
    </div>
  )
}

export default App
