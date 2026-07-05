export interface VeeraResponse {
  query: string
  whatHappened?: string
  whereItClusters?: string
  whyItLikelyHappened?: string
  whatShouldChange?: string
  indiaUkContext?: string
  dataSources?: string
  trustNote?: string
  rawText?: string
  error?: string
}

export interface MarkerData {
  lat: number
  lng: number
  severity: 'fatal' | 'serious' | 'slight'
  location: string
  count: number
}

export type AgentStatus = 'idle' | 'loading' | 'complete' | 'error'
