import { useState, type KeyboardEvent } from 'react'

interface QueryInputProps {
  onSubmit: (query: string) => void
  isLoading: boolean
}

export default function QueryInput({ onSubmit, isLoading }: QueryInputProps) {
  const [value, setValue] = useState('')
  const [focused, setFocused] = useState(false)

  const canSubmit = !isLoading && value.trim().length > 0

  function submit() {
    const trimmed = value.trim()
    if (!trimmed || isLoading) return
    onSubmit(trimmed)
    setValue('')
  }

  function handleKeyDown(e: KeyboardEvent<HTMLInputElement>) {
    if (e.key === 'Enter') submit()
  }

  return (
    <div
      className="query-bar"
      style={{
        width: '100%',
        height: '72px',
        background: '#0f1f38',
        borderBottom: '1px solid #1e3a52',
        padding: '0 24px',
        display: 'flex',
        alignItems: 'center',
        gap: '12px',
      }}
    >
      <input
        type="text"
        value={value}
        onChange={e => setValue(e.target.value)}
        onKeyDown={handleKeyDown}
        onFocus={() => setFocused(true)}
        onBlur={() => setFocused(false)}
        disabled={isLoading}
        placeholder="Ask Veera about road safety in the UK or India..."
        className="query-input"
        style={{
          flex: 1,
          height: '44px',
          background: '#0a1628',
          border: `1px solid ${focused ? '#3A7CA5' : '#1e3a52'}`,
          borderRadius: '8px',
          padding: '0 16px',
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '14px',
          color: '#f0f4f8',
          outline: 'none',
          boxShadow: focused ? '0 0 0 3px rgba(58,124,165,0.15)' : 'none',
          cursor: isLoading ? 'not-allowed' : 'text',
          transition: 'border-color 0.15s, box-shadow 0.15s',
        }}
      />
      <button
        onClick={submit}
        disabled={!canSubmit}
        className="query-submit"
        style={{
          height: '44px',
          padding: '0 24px',
          background: canSubmit ? '#3A7CA5' : '#1e3a52',
          borderRadius: '8px',
          border: 'none',
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '13px',
          fontWeight: 500,
          color: '#f0f4f8',
          cursor: canSubmit ? 'pointer' : 'not-allowed',
          flexShrink: 0,
        }}
        onMouseEnter={e => {
          if (canSubmit) (e.currentTarget as HTMLButtonElement).style.background = '#2F6690'
        }}
        onMouseLeave={e => {
          if (canSubmit) (e.currentTarget as HTMLButtonElement).style.background = '#3A7CA5'
        }}
      >
        Analyse
      </button>
    </div>
  )
}
