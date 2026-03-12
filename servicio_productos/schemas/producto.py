from typing import Optional
from pydantic import BaseModel


class Producto(BaseModel):
    id: Optional[int] = None
    name: str
    stock: int