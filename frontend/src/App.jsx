import React, {useEffect, useState} from 'react'
import axios from 'axios'
import { Line } from 'react-chartjs-2'
import 'chart.js/auto'

export default function App(){
  const [klines, setKlines] = useState([])
  const [symbol, setSymbol] = useState('BTCUSDT')

  useEffect(()=>{
    fetchKlines()
  },[])

  async function fetchKlines(){
    try{
      const r = await axios.get('http://localhost:8000/prices', {params:{symbol, limit:100}})
      setKlines(r.data.klines.map(k => ({t: new Date(k.open_time), y: parseFloat(k.close)})))
    }catch(e){
      console.error(e)
    }
  }

  const data = {
    datasets: [{ label: symbol, data: klines, tension: 0.2 }]
  }

  return (
    <div className="p-6 font-sans">
      <h1 className="text-2xl mb-4">Finance Analyzer - Demo Dashboard</h1>
      <div className="mb-4">
        <input value={symbol} onChange={e=>setSymbol(e.target.value)} className="border p-2 mr-2"/>
        <button onClick={fetchKlines} className="px-3 py-2 bg-slate-700 text-white rounded">Load</button>
      </div>
      <div style={{maxWidth:900}}>
        <Line data={data} />
      </div>
    </div>
  )
}
