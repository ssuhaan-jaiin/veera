import ReactMarkdown from 'react-markdown'

interface InsightCardProps {
  label: string
  content: string
  variant?: 'default' | 'trust'
  delay?: number
}

export default function InsightCard({ label, content, variant = 'default', delay = 0 }: InsightCardProps) {
  const isTrust = variant === 'trust'

  return (
    <div
      className="insight-card"
      style={{
        background: isTrust ? '#0d1a2e' : '#0a1628',
        border: `1px solid ${isTrust ? '#16425B' : '#1e3a52'}`,
        borderRadius: '8px',
        padding: '16px',
        marginBottom: '8px',
        animationDelay: `${delay}ms`,
      }}
    >
      <div
        style={{
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '10px',
          fontWeight: 600,
          textTransform: 'uppercase',
          letterSpacing: '0.1em',
          color: '#81C3D7',
          marginBottom: '8px',
          paddingBottom: '8px',
          borderBottom: '1px solid #1e3a52',
        }}
      >
        {label}
      </div>
      <div
        style={{
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '13px',
          color: isTrust ? '#94a3b8' : '#D9DCD6',
          lineHeight: 1.6,
          fontStyle: isTrust ? 'italic' : 'normal',
        }}
        className="markdown-content"
      >
        <ReactMarkdown>{content}</ReactMarkdown>
      </div>
    </div>
  )
}
