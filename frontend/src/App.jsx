import {useEffect, useState} from "react";

function App() {
  const [vuelos, setVuelos] = useState([])
  useEffect(() => {
    fetch('http://localhost:8000/api/vuelos/').then(r => r.json()).then(setVuelos)

  }, []);
  return (
      <>
        <h1>Flight Tracker</h1>
        <ul>
          {vuelos.map((dato) => (
              <li key={dato.id}>{dato.call_sign} - {dato.origin_country}</li>
          ))}
        </ul>
      </>
  )
}

export default App
