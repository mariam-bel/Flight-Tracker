import {useEffect, useState} from "react";
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css'
import {estimarPosicion} from "./estimarPosicion.js";


function App() {
  const [vuelos, setVuelos] = useState([]);
  const [error, setError] = useState(null);
  const [paisElegido, setPaisElegido] = useState('');
  const unicos = [...new Set(vuelos.map((x) => x.origin_country))].sort();
  const [ahora, setAhora] = useState(Date.now);

  useEffect(() => {
      const id = setInterval(() => setAhora(Date.now()), 1000);
      return () => clearInterval(id);
  }, []);

  useEffect(() => {
      try {
          function cargarVuelos(){
              fetch(`${import.meta.env.VITE_API_URL}/api/vuelos/`).then(r => r.json()).then(setVuelos)
          }
          cargarVuelos();
          const id = setInterval(cargarVuelos, 30000);
          return () => clearInterval(id);
      } catch (error) {

      }

  }, []);

  return (
      <>
          <h1>Flight Tracker</h1>
          <select value={paisElegido} onChange={(e) => setPaisElegido(e.target.value)}>
              <option value="">Todos</option>
              {unicos.map(u => <option key={u} value={u}>{u}</option> )}
          </select>
        <MapContainer center={[40,-3]} zoom={7} style={{height: '90vh'}}>
            <TileLayer url='https://tile.openstreetmap.org/{z}/{x}/{y}.png' attribution='https://www.openstreetmap.org/copyright'/>
            {vuelos.filter((dato) => (dato.latitude != null && dato.longitude != null) && (paisElegido === '' || paisElegido === dato.origin_country)).map((dato) => (
              <Marker key={dato.id} position={estimarPosicion(dato, ahora)}>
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
