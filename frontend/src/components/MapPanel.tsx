import { MapContainer, TileLayer, CircleMarker, Popup } from 'react-leaflet'
import type { MarkerData } from '../lib/types'

interface MapPanelProps {
  markers: MarkerData[]
}

type Severity = MarkerData['severity']

const markerStyle: Record<Severity, {
  radius: number
  fillColor: string
  fillOpacity: number
  color: string
  weight: number
}> = {
  fatal: {
    radius: 9,
    fillColor: '#ef4444',
    fillOpacity: 0.85,
    color: '#ffffff',
    weight: 1.5,
  },
  serious: {
    radius: 6,
    fillColor: '#f97316',
    fillOpacity: 0.75,
    color: '#ffffff',
    weight: 1,
  },
  slight: {
    radius: 4,
    fillColor: '#eab308',
    fillOpacity: 0.65,
    color: '#ffffff',
    weight: 0.5,
  },
}

const legendItems: { severity: Severity; label: string; color: string }[] = [
  { severity: 'fatal',   label: 'Fatal',   color: '#ef4444' },
  { severity: 'serious', label: 'serious', color: '#f97316' },
  { severity: 'slight',  label: 'Slight',  color: '#eab308' },
]

export default function MapPanel({ markers }: MapPanelProps) {
  return (
    <div style={{ width: '100%', height: '100%', background: '#0a1628', position: 'relative' }}>
      <MapContainer
        center={[54.0, -2.0]}
        zoom={6}
        minZoom={4}
        maxZoom={16}
        zoomControl={false}
        scrollWheelZoom
        style={{ width: '100%', height: '100%' }}
      >
        <TileLayer
          url="https://{s}.basemaps.cartocdn.com/dark_all/{z}/{x}/{y}{r}.png"
          attribution="&copy; CartoDB &copy; OpenStreetMap contributors"
          subdomains="abcd"
          maxZoom={19}
        />

        {markers.map((marker, i) => (
          <CircleMarker
            key={i}
            center={[marker.lat, marker.lng]}
            {...markerStyle[marker.severity]}
          >
            <Popup>
              <div style={{ lineHeight: 1.6 }}>
                <div style={{ fontWeight: 600, marginBottom: '2px' }}>{marker.location}</div>
                <div style={{ textTransform: 'capitalize' }}>{marker.severity}</div>
                <div style={{ color: '#81C3D7' }}>Count: {marker.count}</div>
              </div>
            </Popup>
          </CircleMarker>
        ))}
      </MapContainer>

      <div
        className="map-legend"
        style={{
          position: 'absolute',
          bottom: '32px',
          left: '12px',
          zIndex: 1000,
          background: '#0f1f38',
          border: '1px solid #1e3a52',
          borderRadius: '8px',
          padding: '10px 14px',
          fontFamily: "'DM Sans', sans-serif",
          fontSize: '11px',
          display: 'flex',
          flexDirection: 'column',
          gap: '6px',
        }}
      >
        {legendItems.map(({ label, color }) => (
          <div key={label} style={{ display: 'flex', alignItems: 'center', gap: '8px' }}>
            <svg width="10" height="10" viewBox="0 0 10 10">
              <circle cx="5" cy="5" r="4" fill={color} />
            </svg>
            <span style={{ color: '#D9DCD6' }}>{label}</span>
          </div>
        ))}
      </div>
    </div>
  )
}
