# Flight Tracker

Aplicación web que muestra en un mapa interactivo los vuelos sobre la península ibérica en tiempo real, con datos obtenidos de la [API de OpenSky Network](https://opensky-network.org/).

**Demo:** https://flight-tracker-7g8r.onrender.com

> El backend de la demo se sirve desde mi propio ordenador, así que solo hay vuelos mientras está encendido. Si no lo está, la página muestra un aviso.

![Mapa de vuelos](docs/mapa.png)

## Funcionalidades

- Mapa con un marcador por vuelo; al pulsarlo se ven su indicativo (*call sign*) y su país de origen.
- Filtro de vuelos por país de origen.
- Refresco automático del mapa cada 30 segundos.
- Movimiento suave de los aviones: entre una actualización y otra, su posición se estima cada segundo a partir de la velocidad y el rumbo.
- Actualización periódica de los vuelos desde OpenSky, con manejo de errores de red.
- Aviso en pantalla si la API no está disponible.
- API REST que expone los vuelos en JSON.

## Tecnologías

| Capa | Tecnología |
|---|---|
| Backend | **Python 3.13**, **Django 6.1**, **Django REST Framework**, django-cors-headers |
| Frontend | **React 19** + **Vite**, **React Leaflet** con mapas de OpenStreetMap |
| Datos | **OpenSky Network API** con autenticación **OAuth2** (client credentials), **SQLite** |
| Despliegue | **gunicorn**, **WhiteNoise**, **systemd**, **Tailscale Funnel** y **Render** |
| Calidad | Tests del modelo, del servicio y de la API con `unittest.mock`; **Vitest** y ESLint en el frontend |

## Cómo funciona

```
OpenSky API  →  comando actualizar_vuelos  →  base de datos  →  /api/vuelos/  →  frontend React (mapa)
```

1. El comando `actualizar_vuelos` obtiene un token OAuth2 de OpenSky y descarga los vuelos activos, una vez o cada cierto tiempo.
2. Los vuelos se guardan en la base de datos: los nuevos se crean y los existentes se actualizan.
3. El endpoint `/api/vuelos/` los devuelve en formato JSON.
4. El frontend en React consulta la API cada 30 segundos y dibuja los vuelos en el mapa, filtrados por país si se ha elegido uno.
5. Entre consultas, el frontend estima cada segundo la posición de cada avión con su velocidad y su rumbo (con un máximo de 120 segundos sin datos nuevos).

## Estructura

```
backend/                Proyecto Django
  config/               Ajustes, URLs, ASGI/WSGI
  flights/
    opensky.py          Cliente de OpenSky: token OAuth2
    services.py         Descarga y guardado de vuelos
    management/         Comando actualizar_vuelos
    tests.py            Tests
frontend/               Aplicación React + Vite
docs/                   Capturas
```

## Instalación

Requisitos: Python 3.13, Node.js y una cuenta gratuita en [OpenSky Network](https://opensky-network.org/) para obtener credenciales de API.

```bash
git clone https://github.com/mariam-bel/Flight-Tracker.git
cd Flight-Tracker
```

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate

pip install -r requirements.txt
cp .env.example .env             # y rellena las variables (ver tabla)
python manage.py migrate
```

| Variable | Descripción |
|---|---|
| `OPENSKY_CLIENT_ID` | Client ID de tu cliente de API de OpenSky |
| `OPENSKY_CLIENT_SECRET` | Client secret de tu cliente de API de OpenSky |
| `DJANGO_SECRET_KEY` | Clave secreta de Django (obligatoria) |
| `DJANGO_DEBUG` | `True` solo en desarrollo; si falta, es `False` |
| `DJANGO_ALLOWED_HOSTS` | Dominios del backend, separados por comas |
| `CORS_ALLOWED_ORIGINS` | Direcciones del frontend con `http://` o `https://`, separadas por comas y sin barra final |

Para generar la `DJANGO_SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_urlsafe(50))"
```

> El fichero `.env` está en `.gitignore`: nunca subas tus credenciales al repositorio.

### Frontend

```bash
cd frontend
npm install
cp .env.example .env             # VITE_API_URL apunta al backend (por defecto http://localhost:8000)
```

## Uso

Descarga los vuelos sobre la península ibérica desde OpenSky (con `--limite` puedes guardar solo unos cuantos; sin él se guardan todos):

```bash
cd backend
python manage.py actualizar_vuelos
```

Para mantenerlos actualizados, añade `--cada` con los segundos entre actualizaciones (se detiene con `Ctrl+C`):

```bash
python manage.py actualizar_vuelos --cada 90
```

Arranca el backend y el frontend, cada uno en una terminal:

```bash
cd backend && python manage.py runserver
cd frontend && npm run dev
```

| URL | Qué hay |
|---|---|
| http://localhost:5173/ | Frontend React con el mapa y el filtro |
| http://127.0.0.1:8000/api/vuelos/ | API REST (JSON) |
| http://127.0.0.1:8000/ | Mapa sencillo servido por Django |
| http://127.0.0.1:8000/admin/ | Panel de administración de Django |

## Tests

Backend:

```bash
cd backend
python manage.py test flights
```

Las llamadas a OpenSky se sustituyen por *mocks*, así que los tests no necesitan red ni credenciales.

Frontend (cálculo de la posición estimada):

```bash
cd frontend
npm test
```

## Despliegue

```
navegador  →  Render (frontend estático)
    └──────→  Tailscale Funnel (HTTPS, solo /api)  →  gunicorn + Django  →  SQLite  ←  actualizar_vuelos
```

- **Frontend:** sitio estático en Render, que se vuelve a desplegar con cada `git push`. `VITE_API_URL` apunta a la dirección pública del backend.
- **Backend:** gunicorn ejecuta Django con `DJANGO_DEBUG=False`, y WhiteNoise sirve los archivos estáticos.
- **Procesos:** dos servicios de usuario de systemd, uno para gunicorn y otro para `actualizar_vuelos --cada 90`. Arrancan con el ordenador y se reinician si fallan.
- **Acceso público:** Tailscale Funnel publica únicamente `/api`. El panel de administración no es accesible desde internet.

### Backend

En `backend/.env`, añade el dominio público a `DJANGO_ALLOWED_HOSTS` y la dirección del frontend a `CORS_ALLOWED_ORIGINS`. Después, reúne los archivos estáticos:

```bash
cd backend
python manage.py collectstatic
```

Ejemplo de servicio, en `~/.config/systemd/user/flight-web.service`:

```ini
[Unit]
Description=Flight tracker (gunicorn)

[Service]
WorkingDirectory=/ruta/a/Flight-Tracker/backend
Environment=DJANGO_DEBUG=False
ExecStart=/ruta/a/Flight-Tracker/backend/.venv/bin/gunicorn config.wsgi:application
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
```

`flight-updater.service` es igual, con estas líneas en `[Service]`:

```ini
Environment=PYTHONUNBUFFERED=1
ExecStart=/ruta/a/Flight-Tracker/backend/.venv/bin/python manage.py actualizar_vuelos --cada 90
```

Se activan así:

```bash
systemctl --user daemon-reload
systemctl --user enable --now flight-web flight-updater
loginctl enable-linger           # para que arranquen sin iniciar sesión
```

Y el túnel, que se reanuda solo al reiniciar:

```bash
tailscale funnel --bg --set-path=/api http://127.0.0.1:8000/api
```

### Frontend

En Render, un *Static Site* con esta configuración:

| Ajuste | Valor |
|---|---|
| Root Directory | `frontend` |
| Build Command | `npm install && npm run build` |
| Publish Directory | `dist` |
| `VITE_API_URL` | Dirección pública del backend, sin `/api` ni barra final |

## Desarrollo

Para tener también los *type stubs* de Django y DRF (autocompletado y comprobación de tipos en el editor):

```bash
pip install -r requirements-dev.txt
```

## Próximos pasos

- [x] Tests de la API y del servicio de OpenSky
- [x] Frontend en React + Vite: filtro por país y refresco automático
- [x] Actualización periódica de los vuelos
- [x] Reutilizar el token OAuth2 hasta que caduque
- [x] Movimiento suave de los aviones entre actualizaciones
- [x] Despliegue con demo pública
- [ ] Tests del comando `actualizar_vuelos`
