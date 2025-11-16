import React, {useState} from 'react'
import GenerateQuizTab from './tabs/GenerateQuizTab'
import HistoryTab from './tabs/HistoryTab'
import './index.css'

export default function App(){
  const [tab, setTab] = useState('generate')
  return (
    <div className="container">
      <header className="header">
        <h1>AI Wiki Quiz Generator</h1>
        <p>Enter a Wikipedia URL to generate a quiz (uses LangChain + Gemini).</p>
      </header>
      <div className="card">
        <nav className="nav">
          <button onClick={()=>setTab('generate')} className={'btn ' + (tab==='generate'?'primary':'')}>Generate Quiz</button>
          <button onClick={()=>setTab('history')} className={'btn ' + (tab==='history'?'primary':'')}>History</button>
        </nav>
        {tab==='generate'? <GenerateQuizTab /> : <HistoryTab />}
        <div className="footer">Built with FastAPI (backend) and React (frontend). Use Gemini via LangChain for production.</div>
      </div>
    </div>
  )
}
