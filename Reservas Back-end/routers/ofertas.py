from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Oferta

router = APIRouter()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/")
def listar_ofertas(db: Session = Depends(get_db)):
    ofertas = db.query(Oferta).all()

    return [
        {
            "id": o.id,
            "nombre": o.nombre,
            "descripcion_corta": o.descripcion_corta,
            "descripcion_general": o.descripcion_general,
            "imagen_url": o.imagen_url,
            "precio": o.precio,
            "duracion": o.duracion
        }
        for o in ofertas
    ]