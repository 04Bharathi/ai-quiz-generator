import React, {useState} from 'react'
import axios from 'axios'
import QuizDisplay from '../components/QuizDisplay'

export default function GenerateQuizTab(){
  const [url, setUrl] = useState('')
  const [loading, setLoading] = useState(false)
  const [quiz, setQuiz] = useState(null)
  const generate = async ()=>{
    if(!url || !url.startsWith('http')){ alert('Please enter a valid URL'); return }
    setLoading(true)
    try{
      const res = await axios.post((import.meta.env.VITE_API_HOST||'http://localhost:8000') + '/generate_quiz', {url})
      setQuiz(res.data)
    }catch(e){
      alert(e.response?.data?.detail || e.message)
    }finally{ setLoading(false) }
  }
  return (
    <div>
      <div className="row" style={{marginBottom:12}}>
        <input value={url} onChange={e=>setUrl(e.target.value)} placeholder="https://en.wikipedia.org/wiki/Alan_Turing" className="input" />
        <button onClick={generate} className="btn primary" disabled={loading}>{loading?'Generating...':'Generate Quiz'}</button>
      </div>
      <div style={{marginTop:8}}>
        {quiz ? <QuizDisplay quiz={quiz} /> : <div className="card small">Enter a Wikipedia URL and click Generate Quiz.</div>}
      </div>
    </div>
  )
}
