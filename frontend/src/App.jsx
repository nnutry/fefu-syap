import { useState } from 'react'
import microLegend from './assets/microlegend.png'
import './App.css'

function App() {
  const [count, setCount] = useState(0)

  return (
    <div>
      <div className="image">
        <img src={microLegend} alt="very informative pict" />
      </div>
      <button>Оформить микрозайм</button>
    </div>
  )
}

export default App
