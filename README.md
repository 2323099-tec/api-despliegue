# API RESTful - Proyecto Tópicos para el Despliegue de Aplicaciones

API desarrollada con **FastAPI** para la gestión de inventario, diseñada bajo buenas prácticas de configuración y despliegue.

## Endpoints principales
- `GET /` : Información general y host del servidor.
- `GET /health` : Sonda de salud (*healthcheck*) para monitoreo de disponibilidad.
- `GET /docs` : Documentación interactiva (Swagger UI).
- `GET, POST, PUT, DELETE /api/v1/productos` : Operaciones CRUD de inventario.

## Ejecución local
```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload