import datetime
from typing import Optional
from pydantic import BaseModel


class Cliente(BaseModel):
    run: str
    primer_nombre: str
    segundo_nombre: Optional[str]
    apellido_paterno: str
    apellido_materno: str
    fecha_nacimiento: datetime.date