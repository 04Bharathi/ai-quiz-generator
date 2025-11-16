import React, {useEffect, useState} from 'react'
import axios from 'axios'
import QuizDisplay from '../components/QuizDisplay'

export default function HistoryTab(){
  const [items, setItems] = useState([])
  const [selected, setSelected] = useState(null)
  useEffect(()=>{ fetchHistory() },[])
  async function fetchHistory(){
    const res = await axios.get((import.meta.env.VITE_API_HOST||'http://localhost:8000') + '/history')
    setItems(res.data)
  }
  async function openDetails(id){
    const res = await axios.get((import.meta.env.VITE_API_HOST||'http://localhost:8000') + '/quiz/' + id)
    setSelected(res.data)
  }
  return (
    <div>
      <table className="card" style={{width:'100%', borderCollapse:'collapse'}}>
        <thead><tr><th style={{textAlign:'left',padding:8}}>ID</th><th style={{textAlign:'left',padding:8}}>Title</th><th style={{textAlign:'left',padding:8}}>URL</th><th></th></tr></thead>
        <tbody>
          {items.map(i=>(
            <tr key={i.id} style={{borderTop:'1px solid #eef2ff'}}>
              <td style={{padding:8}}>{i.id}</td>
              <td style={{padding:8}}>{i.title}</td>
              <td style={{padding:8,color:'#2563eb'}}>{i.url}</td>
              <td style={{padding:8}}><button onClick={()=>openDetails(i.id)} className="btn">Details</button></td>
            </tr>
          ))}
        </tbody>
      </table>

      {selected && (
        <div className="card" style={{marginTop:12}}>
          <button className="btn" onClick={()=>setSelected(null)}>Close</button>
          <div style={{marginTop:8}}><QuizDisplay quiz={selected} /></div>
        </div>
      )}
    </div>
  )
}
