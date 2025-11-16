import React, {useState} from 'react'

export default function QuizDisplay({quiz}){
  const [takeMode, setTakeMode] = useState(false)
  const [answers, setAnswers] = useState({})
  const [submitted, setSubmitted] = useState(false)

  if(!quiz) return null

  const handleSelect = (qidx, option) => {
    setAnswers(a => ({...a, [qidx]: option}))
  }
  const submit = ()=> setSubmitted(true)
  const score = ()=> {
    let s=0
    (quiz.quiz||[]).forEach((q,idx)=>{ if(answers[idx] && answers[idx]===q.answer) s++ })
    return s
  }

  return (
    <div>
      <h2 style={{fontSize:20, marginBottom:6}}>{quiz.title}</h2>
      <p className="small" style={{marginBottom:12}}>{quiz.summary}</p>

      <div style={{display:'flex',gap:8,alignItems:'center',marginBottom:12}}>
        <button className={'btn'} onClick={()=>setTakeMode(false)}>View</button>
        <button className={'btn primary'} onClick={()=>{ setTakeMode(true); setSubmitted(false); setAnswers({}) }}>Take Quiz</button>
      </div>

      <div className="grid">
        {(quiz.quiz||[]).map((q, idx)=> (
          <div key={idx} className="quiz-card">
            <div style={{display:'flex',justifyContent:'space-between'}} className="small">Q{idx+1} • {q.difficulty}</div>
            <div style={{fontWeight:600, marginTop:6, marginBottom:8}}>{q.question}</div>
            <div>
              {q.options.map((opt,i)=>{
                const chosen = answers[idx]===opt
                return (
                  <div key={i} style={{marginBottom:6}}>
                    {takeMode ? (
                      <label style={{display:'flex',gap:8,alignItems:'center'}}>
                        <input type="radio" name={'q'+idx} checked={chosen} onChange={()=>handleSelect(idx,opt)} />
                        <span style={{marginLeft:6}}>{opt}</span>
                      </label>
                    ) : (
                      <div style={{marginLeft:6}}>{String.fromCharCode(65+i)}. {opt}</div>
                    )}
                  </div>
                )
              })}
            </div>

            {(!takeMode || submitted) && (
              <div style={{marginTop:8}} className="small"><strong>Answer:</strong> {q.answer}<div className="small" style={{marginTop:4}}>{q.explanation}</div></div>
            )}
          </div>
        ))}
      </div>

      {takeMode && (
        <div style={{marginTop:12}}>
          <button className="btn primary" onClick={submit}>Submit Answers</button>
          {submitted && <div style={{marginTop:10}} className="small">Score: {score()} / {quiz.quiz.length}</div>}
        </div>
      )}

      {quiz.related_topics && (
        <div style={{marginTop:14}}>
          <h3 style={{margin:0, marginBottom:8}}>Related topics</h3>
          <div style={{display:'flex',gap:8,flexWrap:'wrap'}}>
            {quiz.related_topics.map((t,i)=>(<div key={i} className="tag">{t}</div>))}
          </div>
        </div>
      )}
    </div>
  )
}
