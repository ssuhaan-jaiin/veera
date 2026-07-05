const text = "Latitude: 53.746, Longitude: -2.488 experienced 25 total accidents, comprising 11 serious and 14 slight accidents (Source: STATS19). A location at Latitude: 53.747, Longitude: -2.444"
const numPattern = /-?\d+\.\d+/g
const matches = [...text.matchAll(numPattern)]
console.log(matches.map(m => m[0]))
const markers = []
for (let i = 0; i < matches.length - 1; i++) {
  const num1 = parseFloat(matches[i][0])
  const num2 = parseFloat(matches[i+1][0])
  if (num1 >= 49.5 && num1 <= 60.9 && num2 >= -8.2 && num2 <= 2.0) {
    markers.push({ lat: num1, lng: num2 })
    i++
  }
}
console.log(markers)
