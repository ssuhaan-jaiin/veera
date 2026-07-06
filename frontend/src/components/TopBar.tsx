import type { AgentStatus } from '../lib/types'

interface TopBarProps {
  status: AgentStatus
}

const statusConfig: Record<AgentStatus, { bg: string; color: string; label: string; pulse: boolean }> = {
  idle:     { bg: '#1a1d27', color: '#64748b', label: 'Ready',       pulse: false },
  loading:  { bg: '#1e3a52', color: '#81C3D7', label: 'Analysing...', pulse: true  },
  complete: { bg: '#14532d', color: '#22c55e', label: 'Complete',    pulse: false },
  error:    { bg: '#450a0a', color: '#ef4444', label: 'Error',       pulse: false },
}

export default function TopBar({ status }: TopBarProps) {
  const { bg, color, label, pulse } = statusConfig[status]

  return (
    <div
      className="top-bar"
      style={{
        width: '100%',
        height: '60px',
        background: '#0a1628',
        borderBottom: '1px solid #1e3a52',
        padding: '0 24px',
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'space-between',
      }}
    >
      <div style={{ display: 'flex', alignItems: 'center', gap: '12px' }}>
        <img src="/logo.png" alt="Veera Logo" className="top-bar-logo" style={{ height: '32px', objectFit: 'contain' }} />
        <span
          className="top-bar-wordmark"
          style={{
            fontFamily: "'Playfair Display', serif",
            fontSize: '22px',
            color: '#f0f4f8',
            fontWeight: 900,
          }}
        >
          Veera
        </span>
      </div>

      <div
        className={`status-pill${pulse ? ' animate-pulse' : ''}`}
        style={{
          background: bg,
          color,
          padding: '4px 12px',
          borderRadius: '20px',
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '11px',
          fontWeight: 500,
          letterSpacing: '0.05em',
          textTransform: 'uppercase',
        }}
      >
        {label}
      </div>
    </div>
  )
}
