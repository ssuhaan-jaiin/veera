import { useState } from 'react'
import TopBar from './components/TopBar'
import QueryInput from './components/QueryInput'
import MapPanel from './components/MapPanel'
import InsightPanel from './components/InsightPanel'
import { queryVeera, parseMarkers } from './lib/api'
import type { VeeraResponse, AgentStatus, MarkerData } from './lib/types'

export default function App() {
  const [response, setResponse] = useState<VeeraResponse | null>(null)
  const [status, setStatus] = useState<AgentStatus>('idle')
  const [markers, setMarkers] = useState<MarkerData[]>([])

  async function handleQuery(query: string) {
    setStatus('loading')
    const result = await queryVeera(query)
    if (result.rawText) {
      setMarkers(parseMarkers(result.rawText))
    }
    setResponse(result)
    setStatus(result.error ? 'error' : 'complete')
  }

  const isLoading = status === 'loading'

  return (
    <div
      className="app-shell"
      style={{
        height: '100dvh',
        display: 'flex',
        flexDirection: 'column',
        background: '#0a1628',
        overflow: 'hidden',
      }}
    >
      <TopBar status={status} />
      <QueryInput onSubmit={handleQuery} isLoading={isLoading} />

      <div className="main-area">
        <div className="map-col">
          <MapPanel markers={markers} />
        </div>

        <div className="insight-col">
          <InsightPanel response={response} isLoading={isLoading} />
        </div>
      </div>

      <div className="footer-bar" style={{ padding: '8px', textAlign: 'center', background: '#0a1628', borderTop: '1px solid #1e3a52' }}>
        <img src="/VEERA.png" alt="Veera Footer Logo" style={{ height: '24px', opacity: 0.7, transition: 'opacity 0.2s ease' }} />
      </div>
    </div>
  )
}
