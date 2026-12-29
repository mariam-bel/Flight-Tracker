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
      async function cargarVuelos() {
          try {
              const r = await fetch(`${import.meta.env.VITE_API_URL}/api/vuelos/`);

              if(!r.ok) throw new Error(`Error ${r.status}`);
              setVuelos(await r.json());
              setError(null);

          } catch (e) {
              console.error(e);
              setError('La demo no está disponible en estos momentos')
          }
      }
      cargarVuelos();
      const id = setInterval(cargarVuelos, 30000);
      return () => clearInterval(id);

  }, []);

  return (
      <>
          <h1>Flight Tracker</h1>
          {error && <p>{error}</p>}
          <select value={paisElegido} onChange={(e) => setPaisElegido(e.target.value)}>
              <option value="">Todos</option>
              {unicos.map(u => <option key={u} value={u}>{u}</option> )}
          </select>
        <MapContainer center={[40,-3]} zoom={7} style={{height: '90vh'}}>
            <TileLayer url='https://tile.openstreetmap.org/{z}/{x}/{y}.png' attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'/>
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
