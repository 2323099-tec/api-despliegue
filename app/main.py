from fastapi import FastAPI, HTTPException, status
from typing import List
from app.models import Producto, ProductoCreate, ProductoUpdate
from app.config import settings
import socket

app = FastAPI(
    title=settings.app_name,
    description="API RESTful diseñada para prácticas de despliegue en la nube - ISC 7mo.",
    version="1.0.0"
)

# Base de datos simulada en memoria
db_productos: List[Producto] = [
    Producto(id=1, nombre="Servidor Rack 1U", categoria="Infraestructura", precio=45000.0, stock=4),
    Producto(id=2, nombre="Switch Gigabit 24 Puertos", categoria="Redes", precio=6200.0, stock=12)
]


@app.get("/", tags=["General"])
def root():
    return {
        "mensaje": "API operativa",
        "entorno": settings.environment,
        "host": socket.gethostname(),
        "documentacion": "/docs"
    }


@app.get("/health", status_code=status.HTTP_200_OK, tags=["DevOps"])
def health_check():
    """Endpoint crítico para verificar la disponibilidad del servicio."""
    return {"status": "healthy"}


@app.get("/api/v1/productos", response_model=List[Producto], tags=["Productos"])
def listar_productos():
    return db_productos


@app.get("/api/v1/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def obtener_producto(producto_id: int):
    for prod in db_productos:
        if prod.id == producto_id:
            return prod
    raise HTTPException(status_code=404, detail="Producto no encontrado")


@app.post("/api/v1/productos", response_model=Producto, status_code=status.HTTP_201_CREATED, tags=["Productos"])
def crear_producto(producto: ProductoCreate):
    nuevo_id = max([p.id for p in db_productos], default=0) + 1
    nuevo_producto = Producto(id=nuevo_id, **producto.model_dump())
    db_productos.append(nuevo_producto)
    return nuevo_producto


@app.put("/api/v1/productos/{producto_id}", response_model=Producto, tags=["Productos"])
def actualizar_producto(producto_id: int, datos: ProductoUpdate):
    for index, prod in enumerate(db_productos):
        if prod.id == producto_id:
            datos_actualizados = prod.model_dump()
            for k, v in datos.model_dump(exclude_unset=True).items():
                datos_actualizados[k] = v
            db_productos[index] = Producto(**datos_actualizados)
            return db_productos[index]
    raise HTTPException(status_code=404, detail="Producto no encontrado")


@app.delete("/api/v1/productos/{producto_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Productos"])
def eliminar_producto(producto_id: int):
    for index, prod in enumerate(db_productos):
        if prod.id == producto_id:
            db_productos.pop(index)
            return
    raise HTTPException(status_code=404, detail="Producto no encontrado")