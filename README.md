# Flight Tracker

Aplicación web que muestra en un mapa interactivo vuelos en tiempo real, con datos obtenidos de la [API de OpenSky Network](https://opensky-network.org/).

<!-- Añade una captura del mapa en docs/mapa.png y descomenta la línea siguiente -->
<!-- ![Mapa de vuelos](docs/mapa.png) -->

## Tecnologías

- **Python 3.13** y **Django 6.1**
- **Django REST Framework**: API REST que expone los vuelos
- **Leaflet 2.0**: mapa interactivo con OpenStreetMap
- **OpenSky Network API**: datos de vuelos, con autenticación **OAuth2** (client credentials)
- **SQLite** como base de datos

## Cómo funciona

```
OpenSky API  →  comando actualizar_vuelos  →  base de datos  →  /api/vuelos/  →  mapa (/)
```

1. El comando `actualizar_vuelos` obtiene un token OAuth2 de OpenSky y descarga los vuelos activos.
2. Los vuelos se guardan en la base de datos: los nuevos se crean y los existentes se actualizan.
3. El endpoint `/api/vuelos/` los devuelve en formato JSON.
4. La página principal (`/`) consulta la API y dibuja un marcador por vuelo. Al pulsar un marcador se ven su indicativo (*call sign*) y su país de origen.

## Instalación

Requisitos: Python 3.13 y una cuenta gratuita en [OpenSky Network](https://opensky-network.org/) para obtener credenciales de API.

```bash
git clone https://github.com/mariam-bel/Flight-Tracker.git
cd Flight-Tracker/backend

python -m venv .venv
source .venv/bin/activate        # En Windows: .venv\Scripts\activate

pip install -r requirements.txt
python manage.py migrate
```

## Configuración

Copia el fichero de ejemplo y rellénalo con tus credenciales de OpenSky (las encontrarás en tu cuenta, en el apartado de clientes de API):

```bash
cp .env.example .env
```

| Variable | Descripción |
|---|---|
| `OPENSKY_CLIENT_ID` | Client ID de tu cliente de API de OpenSky |
| `OPENSKY_CLIENT_SECRET` | Client secret de tu cliente de API de OpenSky |

> El fichero `.env` está en `.gitignore`: nunca subas tus credenciales al repositorio.

## Uso

Descarga vuelos desde OpenSky (`--limite` indica cuántos guardar, 10 por defecto):

```bash
python manage.py actualizar_vuelos --limite 50
```

Arranca el servidor:

```bash
python manage.py runserver
```

| URL | Qué hay |
|---|---|
| http://127.0.0.1:8000/ | Mapa con los vuelos |
| http://127.0.0.1:8000/api/vuelos/ | API REST (JSON) |
| http://127.0.0.1:8000/admin/ | Panel de administración de Django |

## Desarrollo

Para tener también los *type stubs* de Django y DRF (autocompletado y comprobación de tipos en el editor):

```bash
pip install -r requirements-dev.txt
```

## Próximos pasos

- [ ] Tests de la API y del servicio de OpenSky
- [ ] Frontend en React + Vite: listado de vuelos, filtro por país y refresco automático
- [ ] Actualización periódica de los vuelos, reutilizando el token OAuth2 hasta que caduque
