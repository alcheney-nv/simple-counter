import { useState } from 'react'
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <div className="app">
      <div className="card">
        <h1 className="title">Counter</h1>
        <div className="counter">
          <button
            className="btn btn-minus"
            onClick={() => setCount(c => c - 1)}
            aria-label="Decrease"
          >
            −
          </button>
          <input
            className="display"
            type="text"
            value={count}
            readOnly
          />
          <button
            className="btn btn-plus"
            onClick={() => setCount(c => c + 1)}
            aria-label="Increase"
          >
            +
          </button>
        </div>
      </div>
    </div>
  )
}

export default App
