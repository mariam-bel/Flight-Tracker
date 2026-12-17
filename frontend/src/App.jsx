import {useEffect, useState} from "react";
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css'

function App() {
  const [vuelos, setVuelos] = useState([])
  useEffect(() => {
    fetch('http://localhost:8000/api/vuelos/').then(r => r.json()).then(setVuelos)

  }, []);
  return (
      <>
        <h1>Flight Tracker</h1>
        <MapContainer center={[40,-3]} zoom={3} style={{height: '90vh'}}>
            <TileLayer url='https://tile.openstreetmap.org/{z}/{x}/{y}.png'/>
            {vuelos.filter((dato) => dato.latitude != null && dato.longitude != null).map((dato) => (
              <Marker key={dato.id} position={[dato.latitude, dato.longitude]}>
                  <Popup>
                      {dato.call_sign} - {dato.origin_country}
                  </Popup>

              </Marker>
          ))}
        </MapContainer>
      </>
  )
}

export default App
