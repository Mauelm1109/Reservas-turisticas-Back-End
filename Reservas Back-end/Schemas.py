from pydantic import BaseModel


class ReservaCreate(BaseModel):
    nombre_cliente: str
    correo: str
    telefono: str
    oferta_id: int
    cantidad_personas: int
    fecha_viaje: str


class AdminLogin(BaseModel):
    usuario: str
    password: str