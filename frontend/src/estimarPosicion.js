
export function estimarPosicion(dato, ahora) {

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
