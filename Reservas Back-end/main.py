from fastapi import FastAPI
from database import engine
from models import Base
from routers.ofertas import router as ofertas_router
from routers.reservas import router as reservas_router
from routers import admins

app = FastAPI()

app.include_router(ofertas_router, prefix="/ofertas", tags=["Ofertas"])
app.include_router(reservas_router, prefix="/reservas", tags=["Reservas"])
app.include_router(admins.router, prefix="/admins", tags=["Admin"])

Base.metadata.create_all(bind=engine)


@app.get("/")
def inicio():
    return {"mensaje": "Backend funcionando"}