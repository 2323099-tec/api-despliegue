from pydantic import BaseModel, Field
from typing import Optional


class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=100, json_schema_extra={"example": "Laptop Dell XPS"})
    categoria: str = Field(..., json_schema_extra={"example": "Cómputo"})
    precio: float = Field(..., gt=0, json_schema_extra={"example": 25500.50})
    stock: int = Field(..., ge=0, json_schema_extra={"example": 10})


class ProductoCreate(ProductoBase):
    pass


class ProductoUpdate(BaseModel):
    nombre: Optional[str] = None
    categoria: Optional[str] = None
    precio: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)


class Producto(ProductoBase):
    id: int