from sqlalchemy import Column, Integer, String, Float, Date, Text,DECIMAL,JSON
from database import Base

class Oferta(Base):
    __tablename__ = "ofertas"

    id = Column(Integer, primary_key=True, autoincrement=True)

    nombre = Column(String(100), nullable=False)
    descripcion_corta = Column(Text, nullable=False)
    descripcion_general = Column(Text, nullable=False)

    imagen_url = Column(String(255), nullable=False)
    imagen_secundaria = Column(String(255), nullable=True)

    imagen_galeria_1 = Column(String(255), nullable=False)
    imagen_galeria_2 = Column(String(255), nullable=False)
    imagen_galeria_3 = Column(String(255), nullable=False)

    precio = Column(DECIMAL(10, 2), nullable=False)

    duracion = Column(String(50), nullable=False)
    hospedaje = Column(String(100), nullable=False)
    transporte = Column(String(100), nullable=False)
    comidas = Column(String(100), nullable=False)

    itinerario = Column(JSON, nullable=False)
    incluye = Column(JSON, nullable=False)
    no_incluye = Column(JSON, nullable=False)

class Reserva(Base):
    __tablename__ = "reservas"

    id = Column(Integer, primary_key=True)

    nombre = Column(String(100))
    email = Column(String(100))
    telefono = Column(String(20))

    destino_id = Column(Integer)

    cantidad_personas = Column(Integer)

    fecha_viaje = Column(Date)

    metodo_pago = Column(String(50))

    precio_total = Column(Float)

    estado = Column(String(50))