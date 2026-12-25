import {useEffect, useState} from "react";
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css'

function estimarPosicion(dato, ahora) {
    if (dato.velocity == null || dato.track == null) {
        return [dato.latitude, dato.longitude];
    }

    const segundos = (ahora - new Date(dato.last_seen).getTime()) / 1000;
    const segundos_limitados = Math.min(Math.max(segundos, 0), 120);

    const distancia = dato.velocity * segundos_limitados;

    // Pasamos ángulos a radianes
    const rumbo = dato.track * Math.PI / 180;
    const latitud_rad = dato.latitude * Math.PI / 180;

    // Repartimos distancia en dos direcciones
    const norte = distancia * Math.cos(rumbo);
    const este = distancia * Math.sin(rumbo);

    // Convertimos los metros en grados
    const latitud_grad = norte / 111320;
    const longitud_grad = este / (111320 * Math.cos(latitud_rad));

    return [dato.latitude + latitud_grad, dato.longitude + longitud_grad];
}

function App() {
  const [vuelos, setVuelos] = useState([]);
  const [paisElegido, setPaisElegido] = useState('');
  const unicos = [...new Set(vuelos.map((x) => x.origin_country))].sort();
  const [ahora, setAhora] = useState(Date.now);

  useEffect(() => {
      const id = setInterval(() => setAhora(Date.now()), 1000);
      return () => clearInterval(id);
  }, []);

  useEffect(() => {
      function cargarVuelos(){
          fetch(`${import.meta.env.VITE_API_URL}/api/vuelos/`).then(r => r.json()).then(setVuelos)
      }
      cargarVuelos();
      const id = setInterval(cargarVuelos, 30000);
      return () => clearInterval(id);

  }, []);

  return (
      <>
          <h1>Flight Tracker</h1>
          <select value={paisElegido} onChange={(e) => setPaisElegido(e.target.value)}>
              <option value="">Todos</option>
              {unicos.map(u => <option key={u} value={u}>{u}</option> )}
          </select>
        <MapContainer center={[40,-3]} zoom={7} style={{height: '90vh'}}>
            <TileLayer url='https://tile.openstreetmap.org/{z}/{x}/{y}.png'/>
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
