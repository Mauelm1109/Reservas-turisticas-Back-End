from sqlalchemy import Column, Integer, String, Text
from database import Base

class Oferta(Base):
    __tablename__ = "ofertas"

    id = Column(Integer, primary_key=True, index=True)

    nombre = Column(String(200))
    descripcion_corta = Column(Text)
    descripcion_general = Column(Text)

    imagen_url = Column(String(255))
    imagen_secundaria = Column(String(255))

    imagen_galeria_1 = Column(String(255))
    imagen_galeria_2 = Column(String(255))
    imagen_galeria_3 = Column(String(255))

    precio = Column(Integer)

    duracion = Column(String(100))
    hospedaje = Column(String(100))
    transporte = Column(String(100))
    comidas = Column(String(100))

    incluye = Column(Text)
    no_incluye = Column(Text)

    itinerario = Column(Text)

    activo = Column(Integer, default=1)


class Reserva(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True, index=True)

    nombre_cliente = Column(String(200))
    correo = Column(String(200))
    telefono = Column(String(50))

    oferta_id = Column(Integer)

    cantidad_personas = Column(Integer)

    estado = Column(String(50), default="Pendiente")