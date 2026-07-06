import type { VeeraResponse } from '../lib/types'
import InsightCard from './InsightCard'

interface InsightPanelProps {
  response: VeeraResponse | null
  isLoading: boolean
}

import { useState, useEffect } from 'react'

function AnimatedLoader() {
  const messages = [
    "Routing query to Orchestrator...",
    "Querying STATS19 and MoRTH data...",
    "Running Spatial Analysis...",
    "Performing Causal Reasoning...",
    "Synthesizing Intelligence Brief..."
  ];
  const [idx, setIdx] = useState(0);

  useEffect(() => {
    const timer = setInterval(() => {
      setIdx((prev) => Math.min(prev + 1, messages.length - 1));
    }, 3000);
    return () => clearInterval(timer);
  }, [messages.length]);

  return (
    <div style={{ display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', height: '100%', gap: '20px' }}>
      <div className="animate-spin rounded-full h-10 w-10 border-t-2 border-b-2 border-[#81C3D7]"></div>
      <div style={{ fontFamily: "'DM Sans', sans-serif", fontSize: '14px', color: '#81C3D7', animation: 'pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite', textAlign: 'center' }}>
        {messages[idx]}
      </div>
    </div>
  )
}

export default function InsightPanel({ response, isLoading }: InsightPanelProps) {
  return (
    <div
      className="insight-panel"
      style={{
        height: '100%',
        overflowY: 'auto',
        padding: '20px',
        background: '#0f1f38',
      }}
    >
      {isLoading && (
        <AnimatedLoader />
      )}

      {!isLoading && response === null && (
        <div
          style={{
            height: '100%',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            fontFamily: "'DM Sans', sans-serif",
            fontSize: '13px',
            color: '#64748b',
            textAlign: 'center',
          }}
        >
          Ask Veera a question to see road safety insights here
        </div>
      )}

      {!isLoading && response !== null && (
        <>
          {response.error && (
            <div
              style={{
                background: '#450a0a',
                border: '1px solid #ef4444',
                borderRadius: '8px',
                padding: '16px',
                marginBottom: '8px',
              }}
            >
              <div
                style={{
                  fontFamily: "'DM Sans', sans-serif",
                  fontSize: '10px',
                  fontWeight: 600,
                  textTransform: 'uppercase',
                  letterSpacing: '0.1em',
                  color: '#ef4444',
                  marginBottom: '8px',
                  paddingBottom: '8px',
                  borderBottom: '1px solid #ef4444',
                }}
              >
                Error
              </div>
              <div
                style={{
                  fontFamily: "'DM Sans', sans-serif",
                  fontSize: '13px',
                  color: '#ef4444',
                  lineHeight: 1.6,
                }}
              >
                {response.error}
              </div>
            </div>
          )}

          {!response.error && (() => {
            const cards = [
              response.whatHappened && { label: 'What Happened', content: response.whatHappened },
              response.whereItClusters && { label: 'Where It Clusters', content: response.whereItClusters },
              response.whyItLikelyHappened && { label: 'Why It Happened', content: response.whyItLikelyHappened },
              response.whatShouldChange && { label: 'Recommendations', content: response.whatShouldChange },
              response.indiaUkContext && { label: 'India vs UK', content: response.indiaUkContext },
              response.dataSources && { label: 'Sources', content: response.dataSources },
              response.trustNote && { label: 'Trust & Transparency', content: response.trustNote, variant: 'trust' as const },
            ].filter((c): c is { label: string; content: string; variant?: 'trust' } => Boolean(c))

            return cards.map((card, i) => (
              <InsightCard key={card.label} label={card.label} content={card.content} variant={card.variant} delay={i * 60} />
            ))
          })()}
        </>
      )}
    </div>
  )
}
