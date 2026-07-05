import axios from 'axios'
import type { VeeraResponse } from './types'

const BASE_URL = import.meta.env.VITE_API_URL || ''

// Configure axios to handle CORS
axios.defaults.headers.common['Content-Type'] = 'application/json'

function parseVeeraOutput(rawText: string): VeeraResponse {
  const result: VeeraResponse = { query: '', rawText }

  const sections: Record<string, keyof VeeraResponse> = {
    'QUERY': 'query',
    'WHAT HAPPENED': 'whatHappened',
    'WHERE IT CLUSTERS': 'whereItClusters',
    'WHY IT LIKELY HAPPENED': 'whyItLikelyHappened',
    'WHAT SHOULD CHANGE': 'whatShouldChange',
    'INDIA / UK CONTEXT': 'indiaUkContext',
    'DATA SOURCES': 'dataSources',
    'TRUST NOTE': 'trustNote',
  }

  // Remove markdown from headers to normalize the text for parsing
  const normalizedText = rawText.replace(/\*\*(.*?)\*\*/g, '$1').replace(/^###?\s+/gm, '')

  const sectionKeys = Object.keys(sections)

  for (let i = 0; i < sectionKeys.length; i++) {
    const currentKey = sectionKeys[i]
    const nextKey = sectionKeys[i + 1]

    const startMarker = currentKey + '\n'
    const startIdx = normalizedText.indexOf(startMarker)
    if (startIdx === -1) continue

    const contentStart = startIdx + startMarker.length
    const endIdx = nextKey ? normalizedText.indexOf(nextKey + '\n', contentStart) : normalizedText.length

    const content = normalizedText.slice(contentStart, endIdx !== -1 ? endIdx : undefined).trim()
    const field = sections[currentKey]
    if (field && content) {
      (result as unknown as Record<string, string>)[field as string] = content
    }
  }

  return result
}

export async function queryVeera(query: string): Promise<VeeraResponse> {
  try {
    const sessionId = `session_${Date.now()}`

    // Step 1: Create a session
    await axios.post(
      `${BASE_URL}/apps/orchestrator/users/user/sessions/${sessionId}`,
      {}
    )

    // Step 2: Send the message
    const response = await axios.post(
      `${BASE_URL}/run`,
      {
        appName: 'orchestrator',
        userId: 'user',
        sessionId: sessionId,
        newMessage: {
          role: 'user',
          parts: [{ text: query }]
        }
      }
    )

    // Step 3: Extract the final text from the response events
    const events = response.data
    let finalText = ''

    if (Array.isArray(events)) {
      for (const event of events) {
        if (event?.content?.role === 'model' && event?.content?.parts) {
          for (const part of event.content.parts) {
            if (part?.text) {
              finalText = part.text
            }
          }
        }
      }
    }

    if (!finalText) {
      return { query, error: 'No response received from agents' }
    }

    return parseVeeraOutput(finalText)
  } catch (err) {
    console.error('Veera API error:', err)
    return {
      query,
      error: err instanceof Error ? err.message : 'Failed to connect to Veera backend'
    }
  }
}

export function parseMarkers(text: string): import('./types').MarkerData[] {
  const markers: import('./types').MarkerData[] = []

  // Extract all floating point numbers
  const numPattern = /-?\d+\.\d+/g
  const matches = [...text.matchAll(numPattern)]

  // Pair consecutive numbers as coordinates
  for (let i = 0; i < matches.length - 1; i++) {
    const num1 = parseFloat(matches[i][0])
    const num2 = parseFloat(matches[i+1][0])

    // Validate bounds for UK coordinates (approx 49.5 to 60.9 Lat, -8.2 to 2.0 Lng)
    if (num1 >= 49.5 && num1 <= 60.9 && num2 >= -8.2 && num2 <= 2.0) {
      markers.push({
        lat: num1,
        lng: num2,
        severity: text.toLowerCase().includes('fatal') ? 'fatal' :
                  text.toLowerCase().includes('serious') ? 'serious' : 'slight',
        location: 'Accident hotspot',
        count: 1
      })
      // Skip the next number since it was used as longitude
      i++
    }
  }

  return markers
}
