import { useState } from 'react'

function App() {
  const [number, setNumber] = useState(null)
  const [message, setMessage] = useState('')
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  async function fetchRandomNumber() {
    setLoading(true)
    setError('')
    try {
      const res = await fetch('/api/random-number/')
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      const data = await res.json()
      setNumber(data.number)
    } catch (err) {
      setError(`Failed to fetch number: ${err.message}`)
    } finally {
      setLoading(false)
    }
  }

  async function fetchRandomMessage() {
    setLoading(true)
    setError('')
    try {
      const res = await fetch('/api/random-message/')
      if (!res.ok) throw new Error(`HTTP ${res.status}`)
      const data = await res.json()
      setMessage(data.message)
    } catch (err) {
      setError(`Failed to fetch message: ${err.message}`)
    } finally {
      setLoading(false)
    }
  }

  return (
    <main className="container">
      <h1>Random API Demo</h1>
      <p className="subtitle">Django REST Backend + React Frontend</p>

      <div className="cards">
        <section className="card">
          <h2>Random Number</h2>
          <div className="result">{number !== null ? number : '—'}</div>
          <button onClick={fetchRandomNumber} disabled={loading}>
            Get Random Number
          </button>
        </section>

        <section className="card">
          <h2>Random Message</h2>
          <div className="result message">{message || 'Click below to get a message'}</div>
          <button onClick={fetchRandomMessage} disabled={loading}>
            Get Random Message
          </button>
        </section>
      </div>

      {error && <p className="error">{error}</p>}
    </main>
  )
}

export default App
