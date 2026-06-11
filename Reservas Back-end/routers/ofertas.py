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
    return ofertas