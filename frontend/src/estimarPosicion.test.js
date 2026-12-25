
import {test,expect} from "vitest";
import {estimarPosicion} from "./estimarPosicion.js"

const visto = "2026-12-25T12:00:00Z";
const ahora = new Date(visto).getTime() + 10000;

test("hacia el norte solo aumenta la latitud", () => {
    const dato = { latitude: 40, longitude: -3, velocity: 200, track: 0, last_seen: visto };

    const [lat, lon] = estimarPosicion(dato, ahora);

    expect(lat).toBeCloseTo(40.01797, 4);
    expect(lon).toBeCloseTo(-3, 4);
});

test("hacia el este solo aumenta la longitud", () => {
    const dato = { latitude: 40, longitude: -3, velocity: 200, track: 90, last_seen: visto };

    const [lat, lon] = estimarPosicion(dato, ahora);

    expect(lat).toBeCloseTo(40, 4);
    expect(lon).toBeCloseTo(-2.97655, 4);
});

test("el vuelo no devuelve velocidad", () => {
    const dato = { latitude: 40, longitude: -3, velocity: null, track: 0, last_seen: visto };

    const [lat, lon] = estimarPosicion(dato, ahora);

    expect([lat, lon]).toEqual([40, -3]);
});

test("el avión se para", () => {
    const dato = { latitude: 40, longitude: -3, velocity: 200, track: 0, last_seen: visto };

    const inicio = new Date(visto).getTime();

    const en120 = estimarPosicion(dato, inicio + 120*1000);
    const en500 = estimarPosicion(dato, inicio + 500*1000);

    expect(en120).toEqual(en500);
});